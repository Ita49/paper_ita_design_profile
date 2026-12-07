#!/usr/bin/env python3
"""
NGO post for Short 01: "Where an NGO's Story Starts: From Spreadsheets to One Record Per Person".

Creates a DRAFT in Sanity (document id starts with "drafts."), so nothing is public until
you open it in Sanity Studio and press Publish. Safe to run more than once (createOrReplace).

Usage (from the site repo folder):
    python3 scripts/publish-ngo-short-01.py --dry                 # print the post, send nothing
    python3 scripts/publish-ngo-short-01.py                       # create the draft
    VIDEO_URL="https://youtu.be/XXXXXXXXXXX" python3 scripts/publish-ngo-short-01.py
        # also adds the video block (ONLY after blog-video-embed.patch is merged and deployed)

Reads SANITY_API_WRITE_TOKEN from the environment or .env.local, like the other publish scripts.
Never names the NGO or any organisation. No em dashes.
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
SLUG = "ngo-short-01-where-the-story-starts"
DOC_ID = "drafts." + SLUG
PUBLISHED_AT = "2026-12-11T12:00:00Z"  # change to the day you publish


def key():
    return secrets.token_hex(6)


def block(text, style="normal"):
    return {"_type": "block", "_key": key(), "style": style, "markDefs": [],
            "children": [{"_type": "span", "_key": key(), "text": text, "marks": []}]}


def visual_flow(steps):
    return {"_type": "visualFlow", "_key": key(), "steps": steps}


def video(url, caption):
    return {"_type": "videoEmbed", "_key": key(), "url": url, "caption": caption}


def build_body(video_url=None):
    body = [
        block("Ask a small NGO where its information lives and the honest answer is usually everywhere. Volunteer sign ups sit in one spreadsheet. Caregiver requests arrive in another file. Hours are buried in someone's inbox, and donations are in a bank statement. None of it connects, so a simple question like who is helping this family this week can take a day to answer."),
    ]
    if video_url:
        body.append(video(video_url, "The 40 second version"))
    body += [
        block("The fix is not more spreadsheets. It is one record per person, whether they volunteer, ask for help, or give. Here is what that changes:"),
        visual_flow([
            "Forms feed the system automatically, so nobody retypes anything.",
            "Every person gets one record, whatever role they play.",
            "The right people are told at the right time.",
            "Questions that used to take a day take a click.",
        ]),
        block("That is the thread running through this whole series: less chasing, and more time for the people an NGO exists to serve."),
        block("A tip for other NGOs", "h3"),
        block("Salesforce's Power of Us program gives eligible nonprofits 10 free licenses. You apply with your registration documents, and once you are approved you can get started. It is worth checking whether your organisation qualifies."),
    ]
    return body


def build_doc(video_url=None):
    return {
        "_id": DOC_ID,
        "_type": "post",
        "title": "Where an NGO's Story Starts: From Spreadsheets to One Record Per Person",
        "slug": {"_type": "slug", "current": SLUG},
        "excerpt": "Most small NGOs run on spreadsheets that never connect. Here is what changes when every volunteer, caregiver and donor has one record, plus a tip on 10 free Salesforce licenses.",
        "publishedAt": PUBLISHED_AT,
        "category": "NGO",
        "tags": ["NGO", "Salesforce", "Nonprofit", "Operations"],
        "body": build_body(video_url),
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
    doc = build_doc(os.environ.get("VIDEO_URL") or None)
    if "--dry" in sys.argv:
        print(json.dumps(doc, indent=2))
        return
    token = load_token()
    if not token:
        sys.exit("No SANITY_API_WRITE_TOKEN found (env or .env.local).")
    url = f"https://{PROJECT_ID}.api.sanity.io/v2024-08-01/data/mutate/{DATASET}"
    payload = json.dumps({"mutations": [{"createOrReplace": doc}]}).encode()
    req = urllib.request.Request(url, data=payload, method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            print("OK", resp.status)
            print(resp.read().decode())
            print("Draft created. Open Sanity Studio, review it, then press Publish.")
    except urllib.error.HTTPError as e:
        print("HTTPError", e.code)
        print(e.read().decode())
        sys.exit(1)


if __name__ == "__main__":
    main()
