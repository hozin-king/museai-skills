"""Local credit ledger. Never contacts a provider or grants permission to spend."""
import argparse
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import re
import sys

from storyboard import load, require, write

TRANSITIONS = {
    "reserved": {"submitted", "unsent"},
    "submitted": {"done", "saved", "failed"},
    "done": {"saved"},
    "saved": set(), "failed": set(), "unsent": set(),
}


def amount(value):
    n = Decimal(str(value))
    require(n.is_finite() and 0 <= n <= 10**12 and n.as_tuple().exponent >= -12,
            "Use nonnegative credits with up to 12 decimal places")
    return n


def ident(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,256}", value),
            "Use an ID, not a URL or a path")
    return value


def digest(obj):
    data = json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()


def totals(rows):
    actual = sum((amount(r["actual"]) for r in rows if r.get("actual") is not None), Decimal(0))
    held = sum((amount(r["estimate"]) for r in rows if r.get("actual") is None), Decimal(0))
    return dict(confirmed=str(actual), unconfirmed=str(held), committed=str(actual + held))


def asset(episode, name):
    path = (episode / name).resolve()
    require(not Path(name).is_absolute() and path.is_relative_to(episode), "Use a path inside the episode")
    return path.is_file() and path.stat().st_size > 0


def status(episode, rows):
    waiting, download, reuse = [], [], []
    for r in rows:
        if r["status"] == "submitted":
            # Independent single-job submissions may both use index zero.
            if not waiting or len(waiting[-1]) == 8 or any(
                    j["index"] == r["index"] for j in waiting[-1]):
                waiting.append([])
            waiting[-1].append(dict(index=r["index"], job_id=r["job_id"]))
        elif r["status"] == "done":
            download.append(r["id"])
        elif r["status"] == "saved":
            (reuse if asset(episode, r["file"]) else download).append(r["id"])
    return dict(credits=totals(rows),
                reconcile=[r["id"] for r in rows if r["status"] == "reserved"],
                jobs_wait=[dict(jobs=batch, timeout_seconds=15) for batch in waiting],
                download=download, available=reuse, jobs=rows)


def reserve(episode, rows, args):
    kind, block = args.kind, ident(args.block)
    params = load(args.params) if args.params else {}
    params = params.get("params", params)
    if kind in ("video", "voice"):
        row = next((b for b in load(episode/"prompts.json") if b["block"] == block), None)
        require(row is not None, "Unknown block. Run prepare first")
        require(row.get("plan_sha256") == digest(load(episode/"plan.json")),
                "Plan changed. Run prepare again and get a fresh estimate")
        if kind == "video" and args.params is None:
            require(row.get("estimate"), "No video estimate prepared")
            params = row["estimate"]["params"]
        require(params.get("prompt") == row["prompt" if kind == "video" else "voice_line"],
                "Expected the exact prepared prompt or narration text in params")
        if kind == "voice":
            ident(params.get("voice_id"))
            require(params.get("voice_type") in ("preset", "element"), "Check voice_type")
        target = row["clip" if kind == "video" else "voice"]
        require(args.retry or not asset(episode, target), f"Inspect existing {target} before paying again")
    require(params.get("count", 1) == 1 and isinstance(params.get("prompt"), str)
            and params["prompt"].strip(), "Provide full params for one result, not a quote reference")
    fingerprint = digest(params)
    prior = [r for r in rows if r["status"] != "unsent" and r["kind"] == kind
             and (r["block"] == block or r["params_sha256"] == fingerprint)]
    for r in prior:
        require(r["status"] in ("saved", "failed"), f"Reconcile job {r['id']} before retrying")
    require(not prior or args.retry, "Existing request. Reuse its output or confirm a paid --retry")
    attempt = 1 + sum(r["block"] == block for r in prior)
    require(kind not in ("video", "voice") or attempt <= 3, "Three attempts already recorded")
    estimate, limit = amount(args.estimate), amount(args.limit)
    require(amount(totals(rows)["committed"]) + estimate <= limit, "Episode credit limit exceeded")
    item = dict(id=len(rows)+1, kind=kind, block=block, attempt=attempt, status="reserved",
                estimate=str(estimate), limit=str(limit), actual=None, model=ident(params["model"]),
                params_sha256=fingerprint, prompt_sha256=hashlib.sha256(params["prompt"].encode()).hexdigest(),
                media_ids=[ident(m["value"]) for m in params.get("medias", [])],
                plan_sha256=digest(load(episode/"plan.json")))
    rows.append(item)
    return item


def record(episode, rows, args):
    require(1 <= args.id <= len(rows), "Unknown local job")
    row = rows[args.id-1]
    old = row["status"]
    new = args.status or ("submitted" if args.job_id else old)
    require(old == new or new in TRANSITIONS[old], f"Invalid transition {old} -> {new}")
    if args.job_id:
        require(old == "reserved" and new == "submitted", "Record the remote ID only once")
        require(not any(r.get("job_id") == args.job_id for r in rows), "Duplicate remote job ID")
        require(args.index is not None and 0 <= args.index < 2**53, "Supply --index from the response")
        row.update(job_id=ident(args.job_id), index=args.index)
    require(new in ("reserved", "unsent") or row.get("job_id"), "Supply --job-id and --index")
    require(not args.file or new == "saved", "Use --status saved when recording a downloaded file")
    if new == "saved":
        file = args.file or row.get("file")
        require(file and asset(episode, file), "Missing or empty local result")
        row.update(file=file)
    if args.actual is not None:
        require(new in ("saved", "failed", "done") and row.get("actual") is None,
                "Only enter a verified final charge once")
        row.update(actual=str(amount(args.actual)))
    if new == "unsent":
        row.update(actual="0")
    row["status"] = new
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    operations = parser.add_subparsers(dest="operation", required=True)
    for name in ("status", "reserve", "record"):
        op = operations.add_parser(name)
        op.add_argument("episode", type=Path)
        if name == "reserve":
            op.add_argument("kind", choices=("video", "voice", "image", "music"))
            op.add_argument("block")
            op.add_argument("--estimate", required=True)
            op.add_argument("--limit", required=True)
            op.add_argument("--params", type=Path)
            op.add_argument("--retry", action="store_true")
        if name == "record":
            op.add_argument("id", type=int)
            op.add_argument("--job-id")
            op.add_argument("--index", type=int)
            op.add_argument("--status", choices=TRANSITIONS)
            op.add_argument("--actual")
            op.add_argument("--file")
    args = parser.parse_args()
    episode = args.episode.resolve(strict=True)
    path, lock = episode/"jobs.json", episode/".jobs.lock"
    require(not path.is_symlink(), "Expected a regular jobs.json")
    # Exclusive creation prevents two agents from spending the same allowance.
    lock.mkdir()
    try:
        rows = load(path)
        require(isinstance(rows, list) and all(r["id"] == i and r["status"] in TRANSITIONS
                                              for i, r in enumerate(rows, 1)),
                "Unrecognized ledger. Reconcile existing jobs first")
        if args.operation == "status":
            result = status(episode, rows)
        else:
            action = reserve if args.operation == "reserve" else record
            result = dict(job=action(episode, rows, args), credits=totals(rows))
            write(path, rows)
    finally:
        lock.rmdir()
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, InvalidOperation, KeyError, TypeError, AttributeError) as error:
        sys.exit(f"jobs: {error}")
