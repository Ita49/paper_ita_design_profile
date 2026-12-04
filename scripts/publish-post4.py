#!/usr/bin/env python3
"""
One-off: publish Post 4 "From Spec to Scaffold: The First 48 Hours" to Sanity.

Usage:
  python3 scripts/publish-post4.py          # reads token from .env.local or env
  SANITY_API_WRITE_TOKEN=xxxx python3 scripts/publish-post4.py
"""
import json, os, secrets, sys, urllib.request, urllib.error

PROJECT_ID = "h13zm2yl"
DATASET = "production"
PUBLISHED_AT = "2026-10-13T09:00:00Z"
SLUG = "from-spec-to-scaffold-the-first-48-hours"


def key():
    return secrets.token_hex(6)


def block(text, style="normal"):
    return {
        "_type": "block",
        "_key": key(),
        "style": style,
        "markDefs": [],
        "children": [{"_type": "span", "_key": key(), "text": text, "marks": []}],
    }


def flow(steps):
    return {"_type": "flowDiagram", "_key": key(), "steps": steps}


body = [
    block("The first real commit on this platform isn't a feature. It's a spec and an empty shell. The second, roughly 48 hours later, is a running app with five risk categories, an incidents table, and a dashboard route that rendered nothing but a title. Almost every decision I'm still living with today was made in that window, before I'd written a single thing a risk officer could actually use."),
    block("This series started with one complaint: risk teams don't have a data problem, they have a fragmentation problem. The register is in one spreadsheet, controls testing in another, incidents in a third. The first 48 hours are where you quietly decide whether you're fixing that or just building a sixth silo. If every module is going to share one taxonomy, one source of truth, you commit to that before the code exists. Retrofit it later and you become the fragmentation you set out to kill."),
    block("So I did something that looks like over-engineering and wasn't: I scaffolded the shape of the whole platform on day one, not a minimal register. Folders and schema for modules I wouldn't touch for months, with one shared taxonomy at the center that incidents, risks, and everything after would point back to."),
    block("What I deliberately under-built was everything cosmetic. No real UI, no validation, no polish. The dashboard route existed and showed a heading. A seed script wrote a handful of fake risks so the database wasn't lying about being empty."),
    block("The reasoning: structure is cheap to add on day one and brutally expensive to retrofit. A shared taxonomy you bolt on in month four means rewriting every module that already assumed its own. Polish is the opposite. It costs almost nothing to defer, and you redo it anyway once you know what the thing actually is."),
    block("The first 48 hours, step by step:"),
    flow([
        "Write the spec: five risk categories, one shared taxonomy, incidents link back to risk.",
        "Scaffold the full platform shape - folders and schema for modules not yet built.",
        "Stand up auth and a single dashboard route (a title, nothing else).",
        "Model risks, categories, and incidents around the shared taxonomy.",
        "Seed fake data so the database isn't empty.",
        "Stop. Resist building real UI until the spine is proven.",
    ]),
    block("What I got wrong", style="h2"),
    block("Scaffolding the whole shape meant I spent day two looking at a dozen folders that felt like progress and were actually just debt with good posture. Empty routes, empty modules, a navigation that promised features that didn't exist. For about a day I mistook structure for a working product, which is its own quiet version of milestone theater, except the only audience was me. The fix was boring and correct: I deleted the fake navigation and let the app be honestly small. One real thing a user can do beats ten routes that only I knew were hollow."),
    block("Where the tool stands now", style="h2"),
    block("After those 48 hours, a risk officer could log in, see the five categories, and add a risk against the shared taxonomy. That was the whole of it. Nothing to report on, nothing to export. But the spine was real, and every module since has hung off it instead of forking away from it."),
    block("Next up: incidents. Specifically, why I made linking an incident to a risk mandatory instead of optional, and why that one rule is the difference between a log and an early-warning system."),
    block("If you've ever scaffolded something and mistaken the folder structure for progress, reply and tell me. I collect these."),
]

doc = {
    "_type": "post",
    "title": "From Spec to Scaffold: The First 48 Hours",
    "slug": {"_type": "slug", "current": SLUG},
    "excerpt": "Why I scaffolded the shape of an entire GRC platform in the first 48 hours - which decisions I deliberately over-built, which I skipped, and the day I mistook empty folders for progress.",
    "publishedAt": PUBLISHED_AT,
    "category": "Risk Management",
    "tags": ["Risk Management", "GRC", "Build in Public", "Architecture"],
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
