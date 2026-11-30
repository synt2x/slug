#!/usr/bin/env python3
"""Turn a string into a URL-safe slug."""

from __future__ import annotations

import argparse
import sys
import unicodedata

__version__ = "1.0.0"

# Cyrillic -> Latin. Keys are lowercase; input is lowercased first.
CYRILLIC = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e",
    "ё": "yo", "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts",
    "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y", "ь": "",
    "э": "e", "ю": "yu", "я": "ya",
    # Ukrainian
    "є": "ye", "і": "i", "ї": "yi", "ґ": "g",
    # Belarusian
    "ў": "u",
}

TRANSLIT_TABLE = str.maketrans(CYRILLIC)


def strip_accents(text: str) -> str:
    """Decompose text with NFKD and drop combining marks."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def transliterate(text: str) -> str:
    """Convert Cyrillic letters to Latin ones."""
    return text.translate(TRANSLIT_TABLE)


def truncate(slug: str, max_len: int, sep: str) -> str:
    """Cut a slug to max_len, preferring a word boundary."""
    if len(slug) <= max_len:
        return slug

    cut = slug[:max_len]
    if slug[max_len] != sep:
        boundary = cut.rfind(sep)
        if boundary > 0:
            cut = cut[:boundary]
    return cut.rstrip(sep)


def slugify(text: str, *, max_len: int | None = None, sep: str = "-") -> str:
    """Return a lowercase URL-safe slug."""
    if sep not in ("-", "_"):
        raise ValueError("separator must be '-' or '_'")
    if max_len is not None and max_len < 0:
        raise ValueError("max_len must be >= 0")

    lowered = text.lower()
    latin = strip_accents(transliterate(lowered))

    parts: list[str] = []
    for char in latin:
        if char.isascii() and char.isalnum():
            parts.append(char)
        else:
            parts.append(sep)

    joined = "".join(parts)
    while sep * 2 in joined:
        joined = joined.replace(sep * 2, sep)
    result = joined.strip(sep)

    if max_len is not None:
        result = truncate(result, max_len, sep)
    return result


def positive_int(value: str) -> int:
    """argparse type for --max-len."""
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if number < 1:
        raise argparse.ArgumentTypeError("must be >= 1")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="slug",
        description="Turn text into a lowercase URL-safe slug.",
        epilog="If TEXT is omitted, input is read from stdin.",
    )
    parser.add_argument(
        "text",
        nargs="?",
        metavar="TEXT",
        help="text to slugify (default: read stdin)",
    )
    parser.add_argument(
        "-m",
        "--max-len",
        type=positive_int,
        metavar="N",
        help="truncate to N characters without breaking a word when possible",
    )
    parser.add_argument(
        "-s",
        "--sep",
        choices=["-", "_"],
        default="-",
        metavar="-|_",
        help="separator between words (default: -)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.text is None:
        try:
            text = sys.stdin.read()
        except (OSError, UnicodeError) as exc:
            print(f"slug: cannot read stdin: {exc}", file=sys.stderr)
            return 1
    else:
        text = args.text

    print(slugify(text, max_len=args.max_len, sep=args.sep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
