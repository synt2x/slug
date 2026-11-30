# Slug

[![CI](https://github.com/synt2x/slug/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/slug/actions/workflows/ci.yml)

**English** | [Русский](README.ru.md)

A tiny CLI that turns any text into a lowercase, URL-safe slug. It transliterates Cyrillic, strips accents via Unicode NFKD, collapses separators and can truncate to a maximum length without cutting words.

Zero dependencies, one file, Python 3.10+.

## Install

With pipx:

```bash
pipx install git+https://github.com/synt2x/slug.git
slug --help
```

Or run the script directly:

```bash
chmod +x slug.py
./slug.py "Моя статья"
```

## Examples

```bash
$ slug "Моя статья: Привет, мир!"
moya-statya-privet-mir

$ slug "Café déjà vu" --sep _
cafe_deja_vu

$ echo "Длинный заголовок статьи" | slug --max-len 20
dlinnyy-zagolovok
```

## Usage

```
slug [TEXT] [--max-len N] [--sep -|_]
```

| Option | Description |
| --- | --- |
| `TEXT` | Text to slugify. If omitted, read from stdin. |
| `-m`, `--max-len N` | Truncate to at most `N` characters, preferring a word boundary. `N` must be >= 1. |
| `-s`, `--sep -\|_` | Word separator. Default: `-`. |
| `--version` | Print the version. |

### Rules

1. Lowercase everything.
2. Transliterate Cyrillic to Latin using the built-in table.
3. Normalize with NFKD and remove diacritics.
4. Replace every non-`[a-zA-Z0-9]` character with the separator.
5. Collapse repeated separators and trim them from both ends.
6. Optionally truncate to `--max-len`, dropping a partial word when possible.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | success (including an empty result) |
| `1` | could not read stdin |
| `2` | bad invocation, e.g. invalid `--max-len` |

## Tests

```bash
make test
```

or:

```bash
python -m pytest tests -v
```

## License

MIT
