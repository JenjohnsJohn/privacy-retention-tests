# privacy-retention-tests

Test a retention decision at the exact expiry boundary.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Try `decision(30, 30, False)` from app.py. The fixture moves to review on day 30. A hold always takes priority. Leave an unknown expiry unset for manual review.

## Limitations

Synthetic day numbers and a caller-defined policy. The module cannot remove records or choose legal deadlines.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
