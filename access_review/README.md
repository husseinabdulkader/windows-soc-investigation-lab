# Account access review

Prioritize a directory access review from a CSV snapshot. Run from the repository root with Python 3.11+.

```sh
python -m access_review.review access_review/accounts.csv --as-of 2026-06-01
```

The five fictional accounts produce four findings. Start with ops02, svc05 and temp04. Check audit03 for residual privilege before reactivation. desk01 has no flags.

Use ISO dates and lowercase true/false values as in the sample. Expiry is the first day without access. The inactivity threshold is inclusive and defaults to 90 days. Missing history stays unknown. A privileged account with any active finding or an enabled account past expiry gets high priority.

Confirm ownership and service use with an administrator before drawing conclusions. The tool has no directory connection and never modifies accounts. Keep real exports outside the repository.

Run `python -m unittest tests.test_access_review` from the repository root.
