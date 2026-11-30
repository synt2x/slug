# Slug

[![CI](https://github.com/synt2x/slug/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/slug/actions/workflows/ci.yml)

**English** · [Русский](README.ru.md)

🔗 A tiny CLI that turns any text into a lowercase, URL-safe slug. Transliterates Cyrillic, strips accents with Unicode NFKD, collapses separators and truncates to `--max-len` without cutting words — **zero dependencies, one file**.

## 🚀 Install

Python 3.10+, zero dependencies.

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

## 🧪 Examples

```bash
# Cyrillic, punctuation, default separator
slug "Моя статья: Привет, мир!"
# moya-statya-privet-mir

# Accents are stripped, underscores instead of dashes
slug "Café déjà vu" --sep _
# cafe_deja_vu

# Read from stdin and cut at a word boundary
echo "Длинный заголовок статьи" | slug --max-len 20
# dlinnyy-zagolovok
```

## ⚙️ Options

```
slug [TEXT] [--max-len N] [--sep -|_]
```

| Option | Description |
| --- | --- |
| `TEXT` | Text to slugify. If omitted, read from stdin. |
| `-m`, `--max-len N` | Truncate to at most `N` characters, preferring a word boundary. `N` must be >= 1. |
| `-s`, `--sep -\|_` | Word separator. Default: `-`. |
| `--version` | Print the version. |

## ✅ Rules

- 🔡 lowercase everything;
- 🔤 transliterate Cyrillic to Latin using the built-in table;
- ✨ normalize with NFKD and remove diacritics;
- 🧹 replace every non-`[a-zA-Z0-9]` character with the separator;
- 🔗 collapse repeated separators and trim them from both ends;
- ✂️ optionally truncate to `--max-len`, dropping a partial word when possible.

## 🚦 Exit codes

| Code | Meaning |
| --- | --- |
| `0` | success (including an empty result) |
| `1` | could not read stdin |
| `2` | bad invocation, e.g. invalid `--max-len` |

## 🧰 Development

```bash
make test
```

or:

```bash
python -m pytest tests -v
```

12 tests cover transliteration, accents, separators, truncation and the CLI.

## 📄 License

MIT
