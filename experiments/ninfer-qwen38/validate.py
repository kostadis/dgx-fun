"""Bounded HTTP integration checks and synthetic long-input retrieval for the trial."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import struct
import time
import urllib.error
import urllib.request
import zlib

parser = argparse.ArgumentParser()
parser.add_argument("--base", default="http://127.0.0.1:8001")
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--long-records", type=int, default=0)
args = parser.parse_args()
report = {"started": time.time(), "checks": []}


def request(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(args.base + path, data=data,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=1800) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(error.read().decode()) from error


report["models"] = request("/v1/models")
model = report["models"]["data"][0]["id"]


def save():
    args.output.write_text(json.dumps(report, indent=2) + "\n")


def chat(messages, **kwargs):
    body = dict(model=model, messages=messages, temperature=0, max_tokens=256,
                chat_template_kwargs={"enable_thinking": False})
    body.update(kwargs)
    return request("/v1/chat/completions", body)


def text(response):
    return response["choices"][0]["message"].get("content") or ""


def check(name, operation, predicate):
    start = time.monotonic()
    try:
        response = operation()
        row = dict(name=name, seconds=time.monotonic() - start,
                   response=response, passed=bool(predicate(response)))
    except Exception as error:
        row = dict(name=name, seconds=time.monotonic() - start,
                   error=repr(error), passed=False)
    report["checks"].append(row)
    save()
    print(name, row["passed"], round(row["seconds"], 2), flush=True)
    return row


schema = {"type": "object", "properties": {"answer": {"type": "integer"}},
          "required": ["answer"], "additionalProperties": False}
check("json_schema", lambda: chat(
    [{"role": "user", "content": "Return 17 times 19 as the integer answer."}],
    response_format={"type": "json_schema", "json_schema": {
        "name": "answer", "schema": schema, "strict": True}}),
    lambda r: json.loads(text(r)) == {"answer": 323})

messages = [{"role": "user", "content": "Use lookup_temperature to get the current temperature in Paris."}]
tool = {"type": "function", "function": {"name": "lookup_temperature",
        "description": "Return the temperature for a city.", "parameters": {
            "type": "object", "properties": {"city": {"type": "string"}},
            "required": ["city"], "additionalProperties": False}}}
tool_row = check("tool_call", lambda: chat(messages, tools=[tool], tool_choice={
    "type": "function", "function": {"name": "lookup_temperature"}}),
    lambda r: r["choices"][0]["message"]["tool_calls"][0]["function"]["name"] == "lookup_temperature"
    and json.loads(r["choices"][0]["message"]["tool_calls"][0]["function"]["arguments"])["city"].lower() == "paris")
if tool_row["passed"]:
    message = tool_row["response"]["choices"][0]["message"]
    call = message["tool_calls"][0]
    check("tool_result_round_trip", lambda: chat(messages + [message, {
        "role": "tool", "tool_call_id": call["id"],
        "content": '{"city":"Paris","temperature_c":15}'}], tools=[tool], tool_choice="none"),
        lambda r: "15" in text(r))

check("thinking_enabled", lambda: chat([{"role": "user", "content":
    "What is 37 times 41? Work it out, then give the answer."}], max_tokens=1024,
    chat_template_kwargs={"enable_thinking": True}, reasoning_effort="low"),
    lambda r: "1517" in text(r).replace(",", "") and bool(
        r["choices"][0]["message"].get("reasoning_content") or
        r["choices"][0]["message"].get("reasoning")))

check("sampled_arithmetic", lambda: chat([{"role": "user", "content":
    "What is 17 times 19? Answer only the number."}], temperature=0.6, seed=604),
    lambda r: text(r).strip() == "323")

# A generated solid red PNG is an exact, self-contained Vision smoke fixture.
def png_chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


png = (b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 128, 128, 8, 2, 0, 0, 0))
       + png_chunk(b"IDAT", zlib.compress((b"\x00" + b"\xff\x00\x00" * 128) * 128))
       + png_chunk(b"IEND", b""))
check("vision_red_square", lambda: chat([{"role": "user", "content": [
    {"type": "text", "text": "What color fills this image? Answer with one color word."},
    {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}}
]}]), lambda r: text(r).strip().lower().rstrip(".") == "red")


def parallel():
    def one(i):
        response = chat([{"role": "user", "content": f"What is {20+i} times 7? Answer only the number."}])
        return dict(index=i, response=response, passed=text(response).strip() == str((20+i)*7))
    with ThreadPoolExecutor(max_workers=8) as pool:
        return list(pool.map(one, range(8)))


check("eight_parallel_arithmetic", parallel, lambda rows: all(r["passed"] for r in rows))

if args.long_records:
    rng = random.Random(20261201)
    records = []
    facts = {}
    positions = {int((args.long_records-1)*fraction): index
                 for index, fraction in enumerate((.01, .25, .5, .75, .99))}
    for i in range(args.long_records):
        if i in positions:
            key = f"NEEDLE_{positions[i]}"
            value = f"{rng.getrandbits(64):016x}"
            facts[key] = value
            records.append(f"Record {i}: {key} has exact value {value}.")
        else:
            records.append(f"Record {i}: shipment {rng.getrandbits(32):08x} passed depot "
                           f"{rng.randrange(1000)}; routine inventory reviewed and approved.")
    prompt = ("Read the archive and retrieve all five NEEDLE values exactly.\n\n"
              + "\n".join(records) + "\n\nReturn a JSON object mapping NEEDLE_0 through NEEDLE_4 to their exact values.")
    report["long_prompt_chars"] = len(prompt)
    report["long_expected"] = facts
    args.output.with_suffix(".prompt.txt").write_text(prompt)
    check("long_retrieval", lambda: chat([{"role": "user", "content": prompt}],
          max_tokens=1024), lambda r: all(v in text(r) for v in facts.values()))

report["finished"] = time.time()
report["passed"] = all(row["passed"] for row in report["checks"])
save()
raise SystemExit(0 if report["passed"] else 1)
