# FastAPI JSON Examples

This API demonstrates two JSON response formats:

- A single JSON object
- A JSON object containing an array

## Run the API

Install FastAPI and Uvicorn, then start the server:

```powershell
pip install fastapi uvicorn
uvicorn API.main:app --reload
```

Open the Swagger documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Single JSON Object

`GET /employee`

```json
{
  "id": 101,
  "name": "Alice Smith",
  "role": "Admin"
}
```

## JSON Object with an Array

`GET /department`

```json
{
  "department": "Engineering",
  "headCount": 2,
  "employees": [
    {
      "id": 101,
      "name": "Alice Smith",
      "role": "Admin"
    },
    {
      "id": 102,
      "name": "Bob Jones",
      "role": "Developer"
    }
  ]
}
```