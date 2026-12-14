"""Extract the same PDF three ways, keeping all text in the ignored trial folder."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

import pymupdf

pdf = Path(sys.argv[1])
root = Path('raw/ocria')
lit = Path(sys.argv[2])


def extract(job):
    arm, page = job
    target = root / arm / f'{page:03}.md'
    target.parent.mkdir(exist_ok=True, parents=True)
    if arm == 'direct':
        with pymupdf.open(pdf) as doc:
            target.write_text(doc[page-1].get_text())
        return
    source = [str(pdf), '--target-pages', str(page)]
    if arm == 'image':
        png = target.with_suffix('.png')
        # MuPDF is not thread safe. Render in an independent process.
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-singlefile',
                        '-r', '144', '-png', str(pdf), str(png.with_suffix(''))], check=True)
        source = [str(png)]
    subprocess.run([lit, 'parse', *source, '--ocr-backend', 'ocria-nano',
                    '--format', 'markdown', '-q', '-o', target], check=True)


for arm in sys.argv[3:] or ['direct', 'lit', 'image']:
    with ThreadPoolExecutor(max_workers=1 if arm == 'direct' else 6) as pool:
        list(pool.map(extract, [(arm, i) for i in range(1,147)]))
