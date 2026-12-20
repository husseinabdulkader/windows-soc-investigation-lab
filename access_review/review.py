"""Read-only review of synthetic account snapshots."""
import argparse
import csv
import json
from datetime import date


def review(rows, as_of, days=90):
    if days < 1:
        raise ValueError("days must be positive")
    seen, findings = set(), []
    for row in rows:
        name = row["account"].strip().casefold()
        if not name or name in seen:
            raise ValueError("Missing or duplicate account")
        seen.add(name)
        for field in ("enabled", "privileged"):
            if row[field] not in ("true", "false"):
                raise ValueError(f"Invalid {field} for {name}")
        active = row["enabled"] == "true"
        admin = row["privileged"] == "true"
        age = None
        if row["last_login"]:
            age = (as_of - date.fromisoformat(row["last_login"])).days
            if age < 0:
                raise ValueError(f"Future login for {name}")
        reasons = []
        if admin and not active:
            reasons.append("disabled account retains privilege")
        if active:
            if row["expires"] and date.fromisoformat(row["expires"]) <= as_of:
                reasons.append("expired access")
            if not row["owner"].strip():
                reasons.append("missing owner")
            if age is None:
                reasons.append("unknown login history")
            elif age >= days:
                reasons.append(f"inactive for {age} days")
        if reasons:
            priority = "high" if active and (admin or "expired access" in reasons) else "routine"
            findings.append(dict(account=name, priority=priority, reasons=reasons))
    return sorted(findings, key=lambda item: (item["priority"], item["account"]))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("snapshot")
    cli.add_argument("--as-of", type=date.fromisoformat, required=True)
    cli.add_argument("--days", type=int, default=90)
    args = cli.parse_args()
    try:
        with open(args.snapshot, encoding="utf-8-sig", newline="") as source:
            print(json.dumps(review(csv.DictReader(source), args.as_of, args.days), indent=2))
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as error:
        cli.error(str(error))
