#!/usr/bin/env python3
"""Decision log: record council predictions, then score them against reality."""
import argparse
import datetime
import json
import pathlib
import sys


def load(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def save(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    tmp.replace(path)


def confidence(text):
    value = int(text)
    if not 0 <= value <= 100:
        raise argparse.ArgumentTypeError("confidence must be 0 to 100")
    return value


def iso_date(text):
    return datetime.date.fromisoformat(text).isoformat()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=pathlib.Path,
                        default=pathlib.Path.home() / ".council" / "everyone.jsonl")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    for name in ("question", "decision", "prediction", "stop"):
        add.add_argument(f"--{name}", required=True)
    add.add_argument("--confidence", type=confidence, required=True)
    add.add_argument("--check", type=iso_date, required=True)
    due = sub.add_parser("due")
    due.add_argument("--today", type=iso_date, default=datetime.date.today().isoformat())
    resolve = sub.add_parser("resolve")
    resolve.add_argument("id", type=int)
    resolve.add_argument("outcome", choices=["yes", "no"])
    sub.add_parser("score")
    # Older Windows consoles cannot print most languages.
    sys.stdout.reconfigure(encoding="utf-8")
    args = parser.parse_args()
    rows = load(args.file)

    if args.command == "add":
        row = {"id": len(rows) + 1}
        for name in ("question", "decision", "prediction", "stop", "confidence", "check"):
            row[name] = getattr(args, name)
        row["outcome"] = None
        save(args.file, rows + [row])
        print(row["id"])
    elif args.command == "due":
        for r in rows:
            if r["outcome"] is None and r["check"] <= args.today:
                print(f"#{r['id']} due {r['check']}: {r['prediction']} ({r['confidence']}%)")
    elif args.command == "resolve":
        row = next((r for r in rows if r["id"] == args.id), None)
        if row is None:
            parser.error(f"no decision #{args.id}")
        if row["outcome"] is not None:
            parser.error(f"decision #{args.id} is already resolved")
        row["outcome"] = args.outcome
        save(args.file, rows)
    else:
        done = [r for r in rows if r["outcome"] is not None]
        print(f"resolved: {len(done)}")
        if done:
            hits = [r["outcome"] == "yes" for r in done]
            brier = sum((r["confidence"] / 100 - hit) ** 2 for r, hit in zip(done, hits)) / len(done)
            print(f"came true: {100 * sum(hits) / len(done):.0f}%")
            print(f"average confidence: {sum(r['confidence'] for r in done) / len(done):.0f}%")
            print(f"brier: {brier:.3f} (0 is perfect, 0.25 is a coin flip)")


if __name__ == "__main__":
    main()
