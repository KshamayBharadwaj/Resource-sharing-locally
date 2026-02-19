# Python Sandbox Project

This repository contains two small experiments:

- `index.html` + `style.css`: a premium five-card UI layout.
- `whatsapptest.py`: a CLI script that schedules WhatsApp messages with `pywhatkit`.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

- Open `index.html` in a browser to view the UI layout.
- Run the scheduler:

```bash
python whatsapptest.py
```

- Run tests:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Notes

- Keep your machine connected to the internet while sending scheduled WhatsApp messages.
- `PyWhatKit_DB.txt` is generated at runtime and ignored by git.
