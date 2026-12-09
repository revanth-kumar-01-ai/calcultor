# Addition API

A small FastAPI service that performs addition only.

## Project structure

```text
app/
├── api/routes/addition.py
├── schemas/addition.py
├── services/calculator.py
└── main.py
tests/
└── test_addition.py
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
uvicorn app.main:app --reload
```

Open the interactive API documentation at <http://127.0.0.1:8000/docs>.

## Endpoint

`POST /api/v1/addition`

Request:

```json
{
  "a": 10,
  "b": 5
}
```

Response:

```json
{
  "result": 15.0
}
```

## Test

```powershell
pytest
```
