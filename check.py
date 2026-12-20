"""Run from the root of the public samples repository, with Python 3.9+."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
indexes = sorted(root.glob('*/INDEX.md')) + sorted(root.glob('editions/*/*/INDEX.md'))
assert len(indexes) == 23
for index in indexes:
    base = index.parent
    tasks = {p.name for p in (base / 'tasks').glob('*') if p.is_file()}
    answers = {p.name for p in (base / 'answers').glob('*') if p.is_file()}
    assert len(tasks) == 48 and answers == tasks, index
    text = index.read_text(encoding='utf-8')
    for section in ('tasks', 'answers', 'examples', 'fragments', 'mistakes'):
        for p in (base / section).glob('*'):
            if not p.is_file():
                continue
            assert p.stat().st_size and '(' + section + '/' + p.name + ')' in text, p
    if base.name == 'esp32':
        for file in ('reading.c', 'reading.h'):
            assert (base / 'modules' / file).is_file()
        assert len(list((base / 'workbench').glob('m*.*'))) == 38
for page in root.rglob('*.md'):
    if 'target' in page.parts or '.git' in page.parts:
        continue
    for target in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
        if target.startswith(('https://', '#')):
            continue
        assert (page.parent / target.split('#')[0]).exists(), (page, target)
print('23 editions, 1,104 task and answer pairs, all index entries and local links verified.')
