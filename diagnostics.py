"""Offline proposal demonstrator. Reads one normalized JSON document from stdin."""
import json
import re
import sys
from collections import Counter
from statistics import median


def require(condition):
    if not condition:
        raise ValueError("invalid input")


def fields(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()))


def number(n):
    require(type(n) is int and 0 <= n <= 10**12)
    return n


def tri(value):
    require(value is None or type(value) is bool)
    return value


def php_status(php):
    fields(php, "panel http https")
    versions, missing = {}, []
    for key in ("panel", "http", "https"):
        value = php[key]
        if value is None or (key == "http" and value == "redirect"):
            missing.append(key)
            continue
        require(isinstance(value, str) and
                re.fullmatch(r"[0-9]{1,2}\.[0-9]{1,2}(?:\.[0-9]{1,3})?", value))
        versions[key] = tuple(map(int, value.split(".")[:2]))
    if len(set(versions.values())) > 1:
        status = "mismatch"
    elif missing:
        status = "incomplete"
    else:
        status = "match"
    return dict(status=status, missing=missing, redirected=php["http"] == "redirect")


def evidence(copy):
    fields(copy, "recorded listed integrity restore")
    for flag in copy.values():
        tri(flag)
    # Flags belong to the same copy. A past restore cannot prove current availability.
    failures = sorted(k for k, v in copy.items() if v is False)
    if failures:
        return dict(status="review", failed=failures)
    for key in ("restore", "integrity", "listed", "recorded"):
        if copy[key]:
            return dict(status=key, failed=[])
    return dict(status="unknown", failed=[])


def availability(pair):
    fields(pair, "before after")
    before, after = tri(pair["before"]), tri(pair["after"])
    if after is None:
        return "unknown"
    if after:
        return "available"
    if before is None:
        return "unavailable_no_baseline"
    return "regression" if before else "already_unavailable"


def trend(samples):
    require(type(samples) is list)
    for x in samples:
        number(x)
    if len(samples) < 4:
        return "insufficient"
    baseline = median(samples[:-1])
    if baseline == 0:
        return "no_baseline"
    return "spike" if samples[-1] >= 2 * baseline else "below_spike_threshold"


def preview(jobs, minutes, free, reserve):
    result, used = [], 0
    for site, duration, size in jobs:
        reasons = []
        if duration > minutes - used:
            reasons.append("time")
        if size > free - reserve:
            reasons.append("space")
        start = None
        if not reasons:
            start = used
            used += duration
            free -= size
        result.append(dict(site=site, start_min=start, defer=reasons))
    return result


def events(rows, sites):
    require(type(rows) is list)
    seen = {}
    for event in rows:
        fields(event, "id site type")
        key, site = number(event["id"]), number(event["site"])
        require(site in sites and event["type"] in ("backup", "upgrade", "restore"))
        require(key not in seen or seen[key] == event)
        seen[key] = event
    return [seen[k] for k in sorted(seen)]


def analyze(doc):
    fields(doc, "schema minutes free_mib reserve_mib sites events")
    require(number(doc["schema"]) == 1 and type(doc["sites"]) is list)
    ids, rows, jobs = set(), [], []
    totals, unknown = Counter(), Counter()
    for s in doc["sites"]:
        fields(s, "id php copy health pending duration_min size_mib history")
        site = number(s["id"])
        require(site not in ids)
        ids.add(site)
        duration, size = number(s["duration_min"]), number(s["size_mib"])
        require(duration and size)
        jobs.append((site, duration, size))
        fields(s["pending"], "core plugins themes")
        for k, value in s["pending"].items():
            unknown[k] += int(value is None)
            totals[k] += 0 if value is None else number(value)
        fields(s["history"], "minutes mib")
        spans, sizes = s["history"]["minutes"], s["history"]["mib"]
        require(type(spans) is list and type(sizes) is list and len(spans) == len(sizes))
        rows.append(dict(site=site, php=php_status(s["php"]), copy=evidence(s["copy"]),
                         health=availability(s["health"]), time_trend=trend(spans),
                         size_trend=trend(sizes), pending=s["pending"]))
    plan = preview(jobs, number(doc["minutes"]), number(doc["free_mib"]),
                   number(doc["reserve_mib"]))
    return dict(schema=1, sites=rows, known_pending=dict(totals),
                sites_missing_counts=dict(unknown), preview=plan,
                events=events(doc["events"], ids))


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result))
    return result


def main():
    try:
        raw = sys.stdin.buffer.read(2_000_001)
        require(len(raw) <= 2_000_000)
        result = analyze(json.loads(raw.decode("utf-8"), object_pairs_hook=unique))
    except (ValueError, RecursionError):
        print("Invalid input. Check the example and field limits.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
