#!/usr/bin/env python3
"""
One-off: publish NGO Week 5 "Matching a Volunteer Is a Safety Decision, Not a
Scheduling One" to Sanity. Reads SANITY_API_WRITE_TOKEN from env or .env.local.
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
PUBLISHED_AT = "2026-10-12T12:00:00Z"
SLUG = "ngo-week-5-volunteer-matching"


def key():
    return secrets.token_hex(6)


def block(text, style="normal"):
    return {
        "_type": "block", "_key": key(), "style": style, "markDefs": [],
        "children": [{"_type": "span", "_key": key(), "text": text, "marks": []}],
    }


def flow(steps):
    return {"_type": "flowDiagram", "_key": key(), "steps": steps}


body = [
    block("When a caregiver asks for support, the obvious question is: which volunteers are free? That turns out to be the easy part. The harder question, the one that actually protects a family, is which volunteers are right for this specific household."),
    block("Done by hand, matching is a coordinator holding a dozen things in their head at once: who's available, who lives close enough, who can drive, whether there are children in the home, what the caregiver actually needs help with. Miss one of those and you haven't just made a scheduling mistake. You've put the wrong people in someone's home."),
    block("So the system does the holding. A coordinator opens the support request, clicks Assign Volunteers, and the match runs against the rules that matter, not just the calendar:"),
    flow([
        "Filter volunteers by status, availability, and proximity to the household.",
        "If the family is beyond transit distance, require at least one volunteer who drives.",
        "If there's a female caregiver or children in the home, a safeguarding rule narrows the eligible pairings.",
        "Rank the remaining options with a match score and show the top pairings.",
        "Coordinator picks one to three volunteers. A skills gap flags a warning that needs an override and a note.",
        "On confirmation, the system creates the Volunteer Job and Shift, sends 48-hour notice emails, and schedules the Meet & Greet if it's the household's first visit.",
    ]),
    block("None of these are scheduling rules. They're safeguarding rules, the kind a coordinator used to carry in their head and hope they never forgot on a busy day. Putting them in the system doesn't replace the coordinator's judgment. It just means that judgment happens on purpose, on every single match, instead of only when someone remembers to ask."),
]

doc = {
    "_type": "post",
    "title": "Matching a Volunteer Is a Safety Decision, Not a Scheduling One",
    "slug": {"_type": "slug", "current": SLUG},
    "excerpt": "Matching a volunteer to a caregiver isn't about who's free. It's about driving distance, who's in the home, and skills. How the system encodes those safeguarding rules into every match.",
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
