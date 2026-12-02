#!/home/matt/claude/.venv/bin/python3
"""Add responsive `sizes` (and loading=lazy where safe) to <img> tags that lack them.

Safe by construction:
- never adds loading=lazy to images marked fetchpriority="high" (hero/above-fold)
- never adds width/height when they can't be determined reliably (handled separately)
"""
import re
from pathlib import Path

# sensible responsive sizes for the site layout (container + main col-lg-8 + sidebar col-lg-4)
SIZES = 'sizes="(max-width: 991px) 100vw, (max-width: 1399px) 66vw, 720px"'

files = [Path('index.html')] + sorted(Path('.').glob('*/index.html'))
files = [f for f in files if 'scripts' not in str(f) and '.playwright' not in str(f)]

total_sizes = 0
total_loading = 0

def process(path):
    t = path.read_text()
    orig = t

    def repl(m):
        tag = m.group(0)
        nonlocal_sizes = 0
        nonlocal_loading = 0
        # add sizes
        if 'sizes=' not in tag:
            # insert sizes right after <img
            tag = tag.replace('<img', '<img ' + SIZES, 1)
            nonlocal_sizes = 1
        # add loading=lazy if missing and not fetchpriority=high
        if 'loading=' not in tag and 'fetchpriority="high"' not in tag and 'fetchpriority="high"'.lower() not in tag.lower():
            tag = tag.replace('<img', '<img loading="lazy"', 1)
            nonlocal_loading = 1
        return tag

    out = re.sub(r'<img\b[^>]*>', repl, t, flags=re.IGNORECASE | re.DOTALL)
    if out != orig:
        path.write_text(out)
        return out, orig
    return None, None

for f in files:
    r = process(f)
    if r and r[0]:
        s = r[0].count('sizes="')
        print(f'{f}: sizes added={s}')

print('done')
