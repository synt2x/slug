# Changelog

## v1.0.0 🚀

### English

First public release.

- 🔗 `slug [TEXT]` — turn text into a lowercase URL-safe slug, or read it from stdin.
- 🔤 Built-in Cyrillic transliteration table, including Ukrainian and Belarusian letters.
- ✨ Unicode NFKD normalization and diacritic removal.
- 🧹 Non-alphanumeric characters become separators; repeats collapse and edges are trimmed.
- ✂️ `--max-len N` truncates at a word boundary when possible.
- 🔡 `--sep -|_` switches between dashes and underscores.
- 🧪 12 pytest tests plus GitHub Actions CI.

### Русский

Первый публичный релиз.

- 🔗 `slug [TEXT]` — превращает текст в URL-safe slug в нижнем регистре или читает его из stdin.
- 🔤 Встроенная таблица транслитерации кириллицы, включая украинские и белорусские буквы.
- ✨ Нормализация Unicode NFKD и удаление диакритики.
- 🧹 Символы вне alphanumeric заменяются разделителями; повторы схлопываются, края обрезаются.
- ✂️ `--max-len N` обрезает результат по границе слова, если это возможно.
- 🔡 `--sep -|_` переключает дефисы и подчёркивания.
- 🧪 12 pytest-тестов и GitHub Actions CI.
