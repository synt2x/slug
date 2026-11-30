# Slug 🔗

**Any text in. A clean URL out.**

Slug turns text into a lowercase, URL-safe string. It transliterates Cyrillic, strips accents, collapses separators and truncates to a maximum length without cutting words.

[[Home|English]] · [[Russian|Русский]]

## 🚀 Install

Python 3.10+, zero dependencies.

```bash
pipx install git+https://github.com/synt2x/slug.git
slug --help
```

## 🧪 Examples

```bash
slug "Моя статья: Привет, мир!"      # moya-statya-privet-mir
slug "Café déjà vu" --sep _           # cafe_deja_vu
echo "Длинный заголовок статьи" | slug --max-len 20  # dlinnyy-zagolovok
```

## ⚙️ Options

| Option | Description |
| --- | --- |
| `TEXT` | Text to slugify. Omit to read stdin. |
| `-m`, `--max-len N` | Truncate to `N` characters, preferring a word boundary. |
| `-s`, `--sep -\_` | Word separator, `-` or `_`. Default: `-`. |
| `--version` | Print the version. |

## ✅ Rules

- 🔡 lowercase everything;
- 🔤 transliterate Cyrillic;
- ✨ NFKD and drop diacritics;
- 🧹 everything outside `[a-zA-Z0-9]` becomes the separator;
- 🔗 collapse repeats and trim the edges;
- ✂️ truncate to `--max-len` without breaking a word when possible.

## 🚦 Exit codes

| Code | Meaning |
| --- | --- |
| `0` | success |
| `1` | could not read stdin |
| `2` | bad invocation |

## Links

[Repository](https://github.com/synt2x/slug) · [Release v1.0.0](https://github.com/synt2x/slug/releases/tag/v1.0.0)
