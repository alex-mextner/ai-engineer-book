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


FOUNDATION = sorted((ROOT / "chapters").glob("??-nlu.txt"))


def test_coverage():
    assert len(FOUNDATION) == 9
    assert sorted(int(p.stem) for p in CHAPTERS) == list(range(10, 43))
    refs = [re.findall(r"^@fig (\w+)", p.read_text(), re.M) for p in CHAPTERS]
    assert all(len(r) == 1 for r in refs)
    assert len(set(r[0] for r in refs)) == len(CHAPTERS)


@pytest.mark.parametrize("chapter", FOUNDATION + CHAPTERS, ids=lambda p: p.stem)
def test_listings(chapter):
    ns = {}
    body = chapter.read_text()
    blocks = list(re.finditer(r"^```run\n(.*?)^```", body, re.S | re.M))
    assert blocks
    for match in blocks:
        prefix = "\n" * body.count("\n", 0, match.start(1))
        exec(compile(prefix + match[1], str(chapter), "exec"), ns)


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


def test_alignment_matches_brute_force():
    """Enumerate distinct monotone pairings, never permutations of skips."""
    from itertools import combinations, product

    source = (ROOT / "products/34.txt").read_text()
    ns = {}
    exec(re.search(r"^```run\n(def align.*?)^```", source, re.S | re.M)[1], ns)
    points = [0, 10, 15, 20, 42, 60]
    cases = [r for i in range(4) for r in combinations(points, i)]
    for y, z in product(cases, repeat=2):
        costs = {}
        for size in range(min(len(y), len(z)) + 1):
            rows = combinations(range(len(y)), size)
            values = combinations(range(len(z)), size)
            for r, v in product(rows, values):
                pairs = tuple(zip(r, v))
                deltas = [abs(y[i] - z[j]) for i, j in pairs]
                if all(delta <= 16 for delta in deltas):
                    costs[pairs] = sum(deltas) + 10 * (len(y) + len(z) - 2 * size)
        expected = min(costs.values())
        optimal = [pairs for pairs, cost in costs.items() if cost == expected]
        actual, steps = ns["align"](y, z)
        assert actual == expected
        if len(optimal) > 1:
            assert steps == "review"
        else:
            assert tuple(pair for pair in steps if None not in pair) == optimal[0]
