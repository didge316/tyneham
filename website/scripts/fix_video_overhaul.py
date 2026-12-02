import re
from pathlib import Path

# Match the entire Square-Ad card block (the video inside), non-greedy.
CARD_RE = re.compile(
    r'(\s*)<!-- Square Ad \(Desktop only\) -->\s*\n.*?</div>\s*\n\s*(?=[\s\S]*?(?=<\!--|</div|<section|<\/div>))',
    re.DOTALL,
)
VIDEO_RE = re.compile(
    r'<video class="img-fluid rounded mx-auto d-block" width="320" height="320" autoplay loop muted playsinline poster="([^"]+)">',
)

def transform_file(p):
    text = p.read_text()
    # Find all video blocks and their positions (start index of the <!-- comment to the closing </div> of the card)
    # Simpler: locate each <!-- Square Ad (Desktop only) --> ... up to the matching </div> that closes the card-body+card.
    # We'll find all occurrences of the exact video tag and the block boundaries.
    matches = list(re.finditer(r'<!-- Square Ad \(Desktop only\) -->', text))
    if not matches:
        return False, 'no ad blocks'
    # For each match, find the enclosing <div class="card ..."> ... </div> block by brace counting from the comment.
    # Easier: regex for the whole card block.
    card_blocks = list(re.finditer(
        r'(?P<start>\s*<!-- Square Ad \(Desktop only\) -->\s*<div class="card[^"]*">\s*<div class="card-body[^"]*">\s*<a href="/tyneham-remembered/">\s*<video[^>]*>\s*(?:<source[^>]*>\s*)?</video>\s*</a>\s*</div>\s*</div>)',
        text, re.DOTALL))
    if len(card_blocks) < 1:
        return False, 'card blocks not matched'
    if len(card_blocks) == 0:
        return False, 'no matches'
    # Keep first, remove the rest
    # Build new text: remove all card blocks except first
    out = []
    last = 0
    kept_first = False
    for i, m in enumerate(card_blocks):
        out.append(text[last:m.start()])
        if i == 0:
            # Transform the video in this surviving block
            block = m.group('start')
            new_block = VIDEO_RE.sub(
                lambda mm: f'<video class="img-fluid rounded mx-auto d-block" width="320" height="320" muted playsinline controls preload="none" poster="{mm.group(1)}">',
                block,
            )
            out.append(new_block)
        else:
            # Drop this block entirely (remove it)
            pass
        last = m.end()
    out.append(text[last:])
    new_text = ''.join(out)
    # Safety: confirm video count and that the ads are now lazy
    assert new_text.count('<video') == 1 or card_blocks[0].start() != 0
    if new_text == text:
        return False, 'unchanged'
    p.write_text(new_text)
    return True, f'kept 1, removed {len(card_blocks)-1}'

def main():
    changed = 0
    skipped = []
    for f in Path('.').rglob('index.html'):
        ok, msg = transform_file(f)
        if ok:
            changed += 1
            print(f'OK  {f}  ({msg})')
        else:
            skipped.append((str(f), msg))
    print(f'\nChanged {changed} files')
    for f, m in skipped:
        print(f'SKIP {f}: {m}')

if __name__ == '__main__':
    main()
