#!/usr/bin/env python3
"""Teen default-safety settings audit pack generator.

Stdlib only. Generates a parent-friendly audit checklist by age band and
platform, and scores a filled-in answers JSON into a prioritized gap report.
It collects no personal data, needs no account, and contains no instructions
for bypassing platform restrictions — it only helps families turn on the
safety defaults platforms already offer.
"""
import argparse
import json
import sys
from pathlib import Path

AGE_BANDS = {
    "10-12": {"daily_limit_min": 60, "note": "Use platform kids/teen modes; "
              "a parent holds the account password."},
    "13-15": {"daily_limit_min": 90, "note": "90-minute daily cap as a "
              "starting point; private account by default."},
    "16-17": {"daily_limit_min": 120, "note": "Agree the cap together; "
              "shift from controls to check-ins."},
}

# Generic, platform-agnostic checks + per-platform setting names.
COMMON_CHECKS = [
    ("private_account", "Account is private / followers approved by hand", "high"),
    ("location_off", "Precise location sharing is off", "high"),
    ("stranger_dm_off", "DMs from non-followers/strangers are off or filtered", "high"),
    ("daily_limit", "Daily time limit is set and agreed", "medium"),
    ("night_quiet", "Night quiet hours / bedtime reminder is on", "medium"),
    ("content_filter", "Sensitive-content filter is at its strictest teen level", "high"),
    ("purchase_approval", "In-app purchases need parent approval", "medium"),
    ("parent_view", "Parent dashboard / family pairing is connected", "medium"),
    ("block_report_known", "Teen can show how to block and report, unaided", "high"),
    ("password_2fa", "Strong password + two-factor login is on", "high"),
]

PLATFORM_NOTES = {
    "snapchat": "Family Center pairing; turn off Snap Map location; "
                "limit who can contact / view story to friends.",
    "tiktok": "Family Pairing; private account; restricted mode; "
              "screen-time limit with passcode.",
    "instagram": "Private account; teen supervision; message controls for "
                 "non-followers; sensitive-content control.",
    "youtube": "Supervised experience / restricted mode; take-a-break and "
               "bedtime reminders; autoplay off.",
    "wechat": "青少年模式 (youth mode) with time limit; moments visibility "
              "limited; stranger add-by-search off.",
}


def checklist(age_band, platforms):
    if age_band not in AGE_BANDS:
        raise ValueError(f"age band must be one of {sorted(AGE_BANDS)}")
    unknown = [p for p in platforms if p not in PLATFORM_NOTES]
    if unknown:
        raise ValueError(f"unknown platforms {unknown}; "
                         f"known: {sorted(PLATFORM_NOTES)}")
    band = AGE_BANDS[age_band]
    lines = [f"# Teen safety settings audit — age {age_band}", "",
             f"Suggested daily cap to start from: **{band['daily_limit_min']} "
             f"minutes**. {band['note']}", ""]
    for platform in platforms:
        lines += [f"## {platform}", f"_{PLATFORM_NOTES[platform]}_", ""]
        for key, label, severity in COMMON_CHECKS:
            lines.append(f"- [ ] ({severity}) {label}  `[{platform}.{key}]`")
        lines.append("")
    lines += ["## Step 0 — registered age check",
              "Confirm the birthdate registered on each account matches the "
              "real age. A wrong registered age silently disables most teen "
              "protections, and no setting below fixes that.", "",
              "## What this will not stop",
              "Filters are imperfect, private chats are not visible to "
              "parents, and a second account defeats account-level settings. "
              "This pack sets a baseline; it is not a guarantee.", "",
              "Sit together for this — it is a settings review, not a "
              "phone search. Re-check monthly; defaults reset after app "
              "updates more often than you'd expect.", ""]
    return "\n".join(lines)


def score(answers):
    """answers: {'platform.check': true/false}. Returns report dict."""
    valid = {f"{p}.{k}" for p in PLATFORM_NOTES for k, _, _ in COMMON_CHECKS}
    severity = {k: s for k, _, s in COMMON_CHECKS}
    label = {k: l for k, l, _ in COMMON_CHECKS}
    gaps, done, invalid = [], 0, []
    for key, value in answers.items():
        if key not in valid:
            invalid.append(key)
            continue
        if value is True:
            done += 1
        else:
            check = key.split(".", 1)[1]
            gaps.append({"key": key, "label": label[check],
                         "severity": severity[check]})
    order = {"high": 0, "medium": 1}
    gaps.sort(key=lambda g: (order[g["severity"]], g["key"]))
    total = done + len(gaps)
    return {"done": done, "total": total,
            "percent": round(100 * done / total) if total else 0,
            "gaps": gaps, "invalid_keys": sorted(invalid)}


def render_score(report):
    lines = [f"# Audit result: {report['done']}/{report['total']} "
             f"({report['percent']}%)", ""]
    if report["invalid_keys"]:
        lines += [f"Ignored unknown keys: {', '.join(report['invalid_keys'])}", ""]
    if not report["gaps"]:
        lines.append("No gaps in what was answered. Re-check monthly.")
    else:
        lines.append("## Fix these first (high severity first)")
        for g in report["gaps"]:
            lines.append(f"- [{g['severity']}] {g['key']} — {g['label']}")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checklist")
    c.add_argument("--age-band", required=True, choices=sorted(AGE_BANDS))
    c.add_argument("--platforms", required=True,
                   help="comma-separated, e.g. snapchat,tiktok")
    c.add_argument("--out")
    s = sub.add_parser("score")
    s.add_argument("--answers", required=True)
    s.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "checklist":
            text = checklist(args.age_band,
                             [p.strip().lower() for p in args.platforms.split(",") if p.strip()])
        else:
            answers = json.loads(Path(args.answers).read_text())
            if not isinstance(answers, dict) or not answers:
                print("answers must be a non-empty JSON object", file=sys.stderr)
                return 1
            text = render_score(score(answers))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.out:
        Path(args.out).write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
