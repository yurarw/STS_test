# STS OCR Extractor

Тестовое задание по извлечению ФИО владельца из фотографий СТС.

## Что делает скрипт:

- берёт все изображения из папки `data`
- прогоняет их через `RapidOCR`
- ищет блок владельца
- извлекает: фамилию, имя, отчество
- печатает результат в терминал
- сохраняет итоговый JSON в `results.json`

## Структура проекта

- `README.md` - описание проекта, установки и запуска.
- `main.py` - точка входа
- `app/config.py` - конфигурация extractor-а.
- `app/document_processor.py` - связывает OCR и extractor
- `app/fio_extractor.py` - логика извлечения ФИО
- `app/models.py` - модели данных
- `app/ocr_service.py` - OCR через `RapidOCR`
- `app/text_utils.py` - вспомогательные функции

- `data/` - входные изображения СТС
- `results.json` - сохранённый результат
- `requirements.txt` - зависимости проекта.


## Требования

- Python 3.10+
- зависимости из `requirements.txt`

## Установка

Создайте виртуальное окружение(я использую conda):

```bash
conda create -n STS_kupriianov python=3.11
```

Активируйте его:

```bash
conda activate STS_kupriianov
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

## Запуск

Положите изображения СТС в папку `data`, затем выполните:

```bash
python main.py
```

## Результат

Во время запуска результат печатается в терминал построчно в формате JSON.

Дополнительно итог сохраняется в файл:

```bash
results.json
```

Пример результата:

```json
[
  {
    "image": "/path/to/image.jpg",
    "surname": "ИВАНОВ",
    "name": "ИВАН",
    "patronymic": "ИВАНОВИЧ"
  }
]
```

## Зависимости

Используются:

- `rapidocr`
- `onnxruntime`
