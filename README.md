# Calculator API

A small FastAPI service for addition and subtraction.

## Project structure

```text
app/
├── api/routes/addition.py
├── api/routes/subtraction.py
├── schemas/addition.py
├── schemas/subtraction.py
├── services/calculator.py
└── main.py
tests/
└── test_subtraction.py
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

## Endpoints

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

`POST /api/v1/subtraction` subtracts `b` from `a`. For example, sending
`{"a": 10, "b": 5}` returns `{"result": 5.0}`.

## Test

```powershell
python -m pytest
```
