# HTTP Status Codes Dataset

[![Support Open Work](https://img.shields.io/badge/Support-Open%20Work-0A0A0A?style=flat&logo=github)](https://github.com/brandonhimpfen/support) 
[![GitHub Sponsor](https://srv-cdn.himpfen.io/badges/github/github-flat.svg)](https://github.com/sponsors/brandonhimpfen) 
[![Buy Me a Coffee](https://srv-cdn.himpfen.io/badges/buymeacoffee/buymeacoffee-flat.svg)](https://buymeacoffee.com/brandonhimpfen) 
[![Ko-Fi](https://srv-cdn.himpfen.io/badges/kofi/kofi-flat.svg)](https://ko-fi.com/brandonhimpfen) 
[![PayPal](https://srv-cdn.himpfen.io/badges/paypal/paypal-flat.svg)](https://paypal.me/brandonhimpfen)

A cleaned, structured, open dataset of HTTP status codes (`100`–`599`) with official titles, response class categories, one-line descriptions, and RFC references.

## Dataset Files

| File | Description |
|---|---|
| `data/http-status-codes.csv` | Main dataset of HTTP status codes in CSV format. |
| `data/http-status-codes.json` | JSON array export for applications and APIs. |
| `data/http-status-codes-by-code.json` | Keyed JSON object lookup indexed by status code string (`"200"`, `"404"`, etc.). |
| `data/http-status-codes-typeahead.json` | Autocomplete dataset formatted for `typeahead.js`. |
| `data/http-status-codes.dat` | Pipe-delimited data export. |
| `data/http-status-titles.txt` | Plain-text list of status codes and titles. |
| `data/stats.json` | Basic dataset summary statistics. |

## Fields

| Field | Description |
|---|---|
| `code` | Three-digit HTTP status code (`100`–`599`). |
| `title` | Official IANA / RFC status phrase. |
| `category` | Response class (`Informational`, `Successful`, `Redirection`, `Client Error`, or `Server Error`). |
| `description` | Concise one-line description of the status code. |
| `rfc` | Primary defining RFC specification. |

## Current Size

This release contains **64 standardized HTTP status code records** across all five HTTP response classes (`1xx`–`5xx`).

## Example

```csv
code,title,category,description,rfc
200,OK,Successful,The request has succeeded and the response contains the requested representation or result.,RFC 9110
301,Moved Permanently,Redirection,The target resource has been assigned a new permanent URI and any future references to this resource ought to use one of the enclosed URIs.,RFC 9110
404,Not Found,Client Error,The origin server did not find a current representation for the target resource or is not willing to disclose that one exists.,RFC 9110
503,Service Unavailable,Server Error,The server is currently unable to handle the request due to a temporary overload or scheduled maintenance.,RFC 9110
```

## Validation

Run the validation script before publishing changes:

```bash
python scripts/validate.py
```

The script checks required headers, status code integer bounds (`100`–`599`), category-to-range alignment, RFC formatting, duplicate codes, and leading or trailing whitespace.

## Recommended Future Improvements

Future releases could add vendor/non-standard status codes (such as Cloudflare `520`–`527` and Nginx `444`/`499`), cacheability indicators, retry-safety flags, and MDN/IANA reference URLs.

## Citation

Citation metadata is available in `CITATION.cff`.

## License

This project is licensed under the MIT License.
