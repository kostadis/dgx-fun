# Campaign-scoped Mneme KP experiment

Read [RESULTS.md](RESULTS.md) for findings and limits.

- [search_campaigns.py](search_campaigns.py): six separately scoped diagnostic searches.
- [run.py](run.py): bounded Claude/SFT/Mneme loop and Claude/Mneme control.
- [summary.json](summary.json): timing, usage and controller list-price estimates.
- [loop](loop/answer.md) and [memory_only](memory_only/answer.md): final answers; adjacent JSON files preserve exact tool actions and retrieved text.
- [verification.json](verification.json): artifact checks.

Scripts depend on this machine's Mneme environment, authenticated Claude CLI and the existing SFT worker on Spark 2. Running them incurs inference usage. These artifacts describe completed runs; no rerun is needed to inspect the results.
