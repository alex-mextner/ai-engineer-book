"""Check the published teaching examples in a fresh namespace per chapter."""

from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = sorted(
    path
    for folder in ("linguistics", "products", "engineering", "models")
    for path in (ROOT / folder).glob("??.txt")
)


def test_coverage():
    assert sorted(int(p.stem) for p in CHAPTERS) == list(range(10, 43))
    refs = [re.findall(r"^@fig (\w+)", p.read_text(), re.M) for p in CHAPTERS]
    assert all(len(r) == 1 for r in refs)
    assert len(set(r[0] for r in refs)) == len(CHAPTERS)


@pytest.mark.parametrize("chapter", CHAPTERS, ids=lambda p: p.stem)
def test_listings(chapter):
    ns = {}
    blocks = re.findall(r"^```run\n(.*?)^```", chapter.read_text(), re.S | re.M)
    assert blocks
    for block in blocks:
        exec(compile(block, str(chapter), "exec"), ns)
