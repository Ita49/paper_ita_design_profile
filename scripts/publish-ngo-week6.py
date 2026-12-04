#!/usr/bin/env python3
"""
One-off: publish NGO Week 6 '"Redundant" Is the Most Expensive Word in Systems Work'
to Sanity. Uses the new visualFlow block. Reads SANITY_API_WRITE_TOKEN from env or .env.local.
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
PUBLISHED_AT = "2026-10-26T12:00:00Z"
SLUG = "ngo-week-6-redundant-flows"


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
    block("I was asked a fair question: now that the newer automation exists, is the old student intake flow redundant? The quick answer was yes. The correct answer, after actually checking, was no. The distance between those two answers is exactly where quiet damage hides."),
    block("On paper the two flows looked like duplicates. Same name, same starting point. The newer one even looked more modern. Deleting the old one would have tidied things up nicely."),
    block("Then I traced what each one actually did. The newer flow covered the machine half of the job: a student submits the form, Salesforce creates their Contact and Student Placement record, notifications fire. And then it stopped, right at the point where a human has to take over. Every step after that, the part that actually decides whether a stranger is safe to place with a vulnerable family, lived only in the old flow I was about to delete."),
    block("So I merged instead of deleting. Students can self-submit now, so the old \"send them back to their school first\" branch is gone. Everything else became one end-to-end flow:"),
    visual_flow([
        "Student self-submits the signup form.",
        "Salesforce creates the Contact and Student Placement record, and fires notifications.",
        "Coordinator reviews the student's suitability.",
        "Interview scheduled, conducted, and recorded.",
        "Compliance documents requested and verified (background check, immunisation, CPR, CPI, resume).",
        "Status set to Ready for Onboarding.",
    ]),
    block("The General Volunteer intake flow, which nothing newer actually replaced, I left exactly where it was."),
    block("\"Redundant\" is one of the most expensive words in this kind of work. Two things that look like duplicates are often each doing one half of a job. The automation was doing the half a computer is good at. The flow I nearly deleted was doing the half that keeps a family safe."),
]

doc = {
    "_type": "post",
    "title": '"Redundant" Is the Most Expensive Word in Systems Work',
    "slug": {"_type": "slug", "current": SLUG},
    "excerpt": "The newer automation looked like it made the old student intake flow redundant. Tracing what each one actually did revealed the automation stopped right where the human safeguarding steps began, the ones I was about to delete.",
    "publishedAt": PUBLISHED_AT,
    "category": "NGO",
    "tags": ["NGO", "Salesforce", "Process Design", "Automation"],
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
