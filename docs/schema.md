# Dataset Schema

The main dataset is `data/http-status-codes.csv`.

| Field | Type | Description |
|---|---:|---|
| `code` | integer | Three-digit HTTP status code between `100` and `599`. |
| `title` | string | Official IANA / RFC status phrase (e.g., `OK`, `Not Found`, `Internal Server Error`). |
| `category` | string | Status class category (`Informational`, `Successful`, `Redirection`, `Client Error`, or `Server Error`). |
| `description` | string | Concise one-line explanation of the status code's semantics. |
| `rfc` | string | Primary defining RFC specification (e.g., `RFC 9110`). |

## Category Mapping

- `100`–`199`: `Informational`
- `200`–`299`: `Successful`
- `300`–`399`: `Redirection`
- `400`–`499`: `Client Error`
- `500`–`599`: `Server Error`
