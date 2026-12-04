#!/usr/bin/env python3
"""
One-off: publish NGO Week 7 "A Visit Nobody Writes Down Didn't Happen" to Sanity.
DRAFT — HOLD until the scheduled date (~2026-11-09). Do not run before then / before
Ita's final sign-off. Uses the visualFlow block. Reads SANITY_API_WRITE_TOKEN from env
or .env.local.
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
PUBLISHED_AT = "2026-11-29T12:00:00Z"
SLUG = "ngo-week-7-home-visit-feedback"


def key():
    return secrets.token_hex(6)


def block(text, style="normal"):
    return {
        "_type": "block", "_key": key(), "style": style, "markDefs": [],
        "children": [{"_type": "span", "_key": key(), "text": text, "marks": []}],
    }


def visual_flow(steps):
    return {"_type": "visualFlow", "_key": key(), "steps": steps}


body = [
    block("A volunteer spends two hours in a family's home. They help with meals, check in on how the caregiver is really doing, maybe notice something that worries them. Then they leave. If none of that gets written down, from the system's point of view it never happened."),
    block("The visit itself is the easy part. The hard part is everything that has to survive after the volunteers drive away: what got done, how the caregiver actually felt, whether something needs escalating, and how many hours to log. Done informally, that lives in someone's memory until the next busy week erases it."),
    block("So the visit is wrapped in a loop that closes itself. Every visit ends the same way, no matter who ran it:"),
    visual_flow([
        "Visit confirmed 48 hours ahead; any cancellation reroutes to rescheduling.",
        "Volunteers run the visit: in-home support, and a well-being check on the caregiver.",
        "Anything concerning gets escalated to a supervisor and logged against the case.",
        "The volunteer submits a visit report in Salesforce.",
        "A feedback email goes to the caregiver.",
        "The coordinator reviews, updates the case notes, and logs the hours for the week.",
    ]),
    block("None of these steps are glamorous. But together they're the difference between a visit and a record of a visit. An organisation that can't say what happened last Tuesday can't spot the family whose situation is quietly getting worse. The loop isn't paperwork. It's how the organisation keeps paying attention after everyone goes home."),
]

doc = {
    "_type": "post",
    "title": "A Visit Nobody Writes Down Didn't Happen",
    "slug": {"_type": "slug", "current": SLUG},
    "excerpt": "The home visit is the easy part. What the system captures afterward, the visit report, caregiver feedback, escalation, and logged hours, is what turns a visit into something the organisation can act on.",
    "publishedAt": PUBLISHED_AT,
    "category": "NGO",
    "tags": ["NGO", "Salesforce", "Automation", "Volunteer Management"],
    "body": body,
}


def load_token():
    tok = os.environ.get("SANITY_API_WRITE_TOKEN")
    if tok:
        return tok
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(repo, ".env.local")
    if os.path.isfile(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("SANITY_API_WRITE_TOKEN="):
                    return line.split("=", 1)[1].strip().strip("'\"")
    return None


def main():
    token = load_token()
    if not token:
        sys.exit("No SANITY_API_WRITE_TOKEN found (env or .env.local).")
    url = f"https://{PROJECT_ID}.api.sanity.io/v2024-08-01/data/mutate/{DATASET}"
    payload = json.dumps({"mutations": [{"create": doc}]}).encode()
    req = urllib.request.Request(
        url, data=payload, method="POST",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            print("OK", resp.status)
            print(resp.read().decode())
    except urllib.error.HTTPError as e:
        print("HTTPError", e.code)
        print(e.read().decode())
        sys.exit(1)


if __name__ == "__main__":
    main()
