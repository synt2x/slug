"""Tests for slug.py."""

import subprocess
import sys
from pathlib import Path

from slug import slugify, truncate

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "slug.py"


def run_cli(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


def test_happy_path_cyrillic() -> None:
    assert slugify("Моя статья: Привет, мир!") == "moya-statya-privet-mir"


def test_empty_string() -> None:
    assert slugify("") == ""


def test_only_symbols() -> None:
    assert slugify("!!! ??? ---") == ""


def test_latin_accents_are_removed() -> None:
    assert slugify("Café déjà vu") == "cafe-deja-vu"


def test_underscore_separator() -> None:
    assert slugify("Привет, мир", sep="_") == "privet_mir"


def test_truncate_on_word_boundary() -> None:
    assert slugify("Моя статья привет мир", max_len=12) == "moya-statya"


def test_truncate_single_long_word() -> None:
    assert slugify("abcdefghij", max_len=4) == "abcd"


def test_truncate_short_input_is_unchanged() -> None:
    assert truncate("abc", 10, "-") == "abc"


def test_cli_reads_stdin() -> None:
    result = run_cli(stdin="Привет, мир!\n")
    assert result.returncode == 0
    assert result.stdout.strip() == "privet-mir"


def test_cli_max_len_and_sep() -> None:
    result = run_cli("Моя статья", "--max-len", "7", "--sep", "_")
    assert result.returncode == 0
    assert result.stdout.strip() == "moya"


def test_cli_rejects_bad_max_len() -> None:
    result = run_cli("test", "--max-len", "0")
    assert result.returncode == 2


def test_cli_version() -> None:
    result = run_cli("--version")
    assert result.returncode == 0
    assert result.stdout.startswith("slug ")
