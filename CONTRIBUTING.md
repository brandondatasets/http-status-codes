# Contributing

Contributions are welcome. Please keep changes small, verifiable, and consistent with the dataset schema.

Before opening a pull request:

1. Update `data/http-status-codes.csv`.
2. Run `python scripts/export_json.py`.
3. Run `python scripts/generate_stats.py`.
4. Run `python scripts/validate.py`.
5. Document any source or methodology changes in `docs/schema.md`.

When adding or correcting records, cite the relevant IANA HTTP Status Code Registry entry or RFC specification in the pull request description.
