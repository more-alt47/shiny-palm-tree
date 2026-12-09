# Service Charge Ledger

Reconcile service charges against a local billing export.

## Quick start

Requires Python 3.11+. No third-party packages.

```sh
python3 app.py sample.json
```

## Reconciling charges

Export one JSON row per charge with a `service` name and an integer `cents` amount. Keep charges in integer cents to avoid rounding drift; currency conversion is out of scope. The output includes a grand total and a subtotal for each service.

During reconciliation, isolate a service with `python3 app.py sample.json --service storage`.
For a fuller example, run `make report` or `make service SERVICE=transfer` against [the month-end export](examples/month-end.json). The Make targets are optional.

The CLI reads the specified local JSON file. It does not load integration configuration.
