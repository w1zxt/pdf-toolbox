# pdf-toolbox

Merge PDFs and extract selected pages locally.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py merge combined.pdf a.pdf b.pdf
python app.py extract a.pdf selected.pdf 1 3
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Локальное объединение PDF и извлечение страниц. Установка и запуск — команды выше. Демонстрационный проект.

## Limitations / Ограничения
No OCR, signature preservation, password removal or sanitization. Process trusted PDFs. / Без OCR и сохранения цифровых подписей; используйте доверенные файлы.

[Portfolio](https://w1zxt.github.io/)
