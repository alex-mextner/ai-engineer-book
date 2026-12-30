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


def test_build_image_dependency():
    """Require the reviewed upstream archive until a patched release replaces it."""
    import tomllib

    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    (package,) = (row for row in lock["package"] if row["name"] == "pillow")
    commit = "f1d7ae17507a9131ee5f7599dd045a6ef4d40e08"
    assert (
        package["source"]["url"]
        == f"https://github.com/python-pillow/Pillow/archive/{commit}.tar.gz"
    )
    assert (
        package["sdist"]["hash"]
        == "sha256:df52016021bf423b62e56a09d5feb303d3ff429c320df4b2dbe7dff6bff25e05"
    )
