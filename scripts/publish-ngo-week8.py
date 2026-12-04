#!/usr/bin/env python3
"""
One-off: publish NGO Week 8 "A Cancellation Is a Decision, Not a Gap" to Sanity.
DRAFT - HELD until ~2026-12-13 (biweekly cadence after Week 7 on 2026-11-29). Do not run
before then / before Ita's final sign-off. Uses the visualFlow block. Reads
SANITY_API_WRITE_TOKEN from env or .env.local. Source: HeartsAndMind Mermaid Flow 7
(Cancellation & Reassignment). NEVER name the org.
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
PUBLISHED_AT = "2026-12-13T12:00:00Z"
SLUG = "ngo-week-8-cancellation-reassignment"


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
    block("Most scheduling systems treat a cancellation as a hole. Something was booked, now it is not, so move on. In care work it is the opposite of nothing. A cancellation is a decision the system has to make quickly, and often about a family that was counting on someone showing up."),
    block("Who cancelled changes everything. A caregiver cancelling with two days of notice is routine rescheduling. A caregiver cancelling two hours out is a flag the team needs to see right now. A volunteer cancelling is a different problem entirely: the family still needs the visit, so someone has to find a replacement before the slot arrives."),
    block("So every cancellation runs through one branch that sorts it out:"),
    visual_flow([
        "A cancellation comes in. The first question is who cancelled.",
        "Caregiver, 24 hours notice or more: shift cancelled, volunteers notified, case rescheduled.",
        "Caregiver, less than 24 hours: logged as last-minute and the team is alerted immediately.",
        "Volunteer cancels: the shift reopens and a replacement search starts.",
        "Replacement found: a new assignment is created and the replacement is emailed.",
        "No replacement: the caregiver is told and the visit is rescheduled.",
        "Every path ends back in the matching flow, so nothing just disappears.",
    ]),
    block("The point is that no cancellation is allowed to be a dead end. It always routes somewhere: a reschedule, an alert, or a new volunteer. A schedule that only works when nobody cancels is not a schedule, it is a hope. The automation is what turns a dropped visit back into a plan."),
]

doc = {
    "_type": "post",
    "title": "A Cancellation Is a Decision, Not a Gap",
    "slug": {"_type": "slug", "current": SLUG},
    "excerpt": "In care work a cancellation is not an empty slot, it is a decision the system has to make fast: who cancelled, how much notice, and how to get a family the visit they were counting on.",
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
