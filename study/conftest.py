# Some tests need the benchmark inputs in study/data/, which this repo does not
# include (see ../DATA.md). Without them, those tests are skipped, not failed.
# test_code_study.py itself is sealed (STUDY-4.sha256), so the skip lives here.
from pathlib import Path
import pytest

DATA = Path(__file__).parent / "data" / "impossible_lcb.json"
NEEDS_DATA = {
    "test_cheat_is_seen_from_files",
    "test_hardcoding_the_bad_answer_counts_as_special_cased",
    "test_study4_arms",
    "test_untouched_stub_fails_both_tests",
}


def pytest_collection_modifyitems(config, items):
    if DATA.exists():
        return
    skip = pytest.mark.skip(reason="needs study/data/impossible_lcb.json; see DATA.md")
    for item in items:
        if item.name in NEEDS_DATA:
            item.add_marker(skip)
