# Teen Safety Settings Audit

[English](README.md) | [中文](README.zh-CN.md)

**A parent-friendly audit of the safety defaults platforms already offer — by age band and platform, with a scored gap report.**

![Overview](docs/overview.png)

After the Snap settlement and the 90-minute daily-cap debate, the practical question for families is simpler: are the private-by-default, location-off, stranger-DM-off settings actually on? This pack turns that into a 20-minute sit-together checklist.

```mermaid
flowchart LR
  A[age band + platforms] --> B[checklist]
  B --> C[review together]
  C --> D[answers.json]
  D --> E[score: gaps, high first]
```

## Quick start

```bash
python3 teen_safety_audit.py checklist --age-band 13-15 --platforms snapchat,tiktok
python3 teen_safety_audit.py score --answers sample/answers.json
# Audit result: 5/8 (62%) — high-severity gaps listed first
```

Age bands suggest starting daily caps: 10–12 → 60 min, 13–15 → 90 min, 16–17 → 120 min (agree it together).

## What's inside

- `teen_safety_audit.py` — checklist generator + scorer (stdlib only)
- `家长沟通话术.md` — scripts that keep it a settings review, not a phone search
- `每周复查表.md` — 5-minute weekly re-check table
- `平台设置速查.md` — where each setting lives, per platform

## Honest limits

- Setting names change with app updates; the checklist says what to verify, verify the exact menu in your app version.
- This is a family settings aid, not medical or legal advice, and it contains no bypass instructions.
- No personal data is collected; answers stay in a local JSON file.

Tests: `python3 -m unittest discover -s tests` (6 tests).
