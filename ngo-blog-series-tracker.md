# NGO Blog Series — Post Tracker

A running tracker for the recurring NGO build-in-public series (category `NGO` in Sanity).
Mirrors the purpose of the Risk Register series plan, but focused on tracking what has
shipped vs. what is due. **Topics for upcoming weeks still need to be filled in by Ita** —
this file currently reconstructs the schedule from what is already published.

**Hard rules (same as all posts):** never name the NGO or any organisation; no em dashes;
don't over-share internal/sensitive detail. See `.claude/skills/blog-update/SKILL.md`.

- **Cadence:** roughly biweekly (see published dates below).
- **Source repo for the actual work:** `github.com/Ita49/heartsandmind` (cloned locally at
  `~/Documents/heartsandmind`). `JOURNAL.md` is the dated change log; the Mermaid flows file
  (`HeartsAndMind_V4S_VolunteerFlows_Mermaid.md`) holds the real end-to-end flows. Pull post
  material from there. **Never name the org in a post** (repo/org name is "Hearts and Mind").
- **Last reconciled against live Sanity:** 2026-11-29.

---

## Published

| # | Publish date | Title | Slug |
|---|---|---|---|
| Intro | 2026-08-21 | New Territory: Designing Operations for an NGO | `new-territory-ngo-project` |
| Week 1 | 2026-08-23 | Most NGOs Aren't Short on Heart - They're Short on Systems | `ngo-week-1-caregiver-request-pipeline` |
| Week 2 | 2026-09-01 | Not Every Volunteer Comes Through the Same Door | `ngo-week-2-student-placement-pipeline` |
| Week 3 | 2026-09-15 | One Field, Two Completely Different Volunteer Journeys | `ngo-week-3-volunteer-routing-logic` |
| Week 4 | 2026-09-28 | Coordinators Shouldn't Be Full-Time Calendar Detectives | `ngo-week-4-meet-greet-scheduling` |
| Week 5 | 2026-10-12 | Matching a Volunteer Is a Safety Decision, Not a Scheduling One | `ngo-week-5-volunteer-matching` |
| Week 6 | 2026-10-26 | "Redundant" Is the Most Expensive Word in Systems Work | `ngo-week-6-redundant-flows` |
| Week 7 | 2026-11-29 | A Visit Nobody Writes Down Didn't Happen | `ngo-week-7-home-visit-feedback` |

## Upcoming / to schedule

| # | Target date | Working title | Status |
|---|---|---|---|
| Week 8 | ~2026-12-13 | A Cancellation Is a Decision, Not a Gap | ✍️ Drafted, HELD — source Mermaid Flow 7 (Cancellation & Reassignment). Run `scripts/publish-ngo-week8.py` on/after the date (final sign-off first), then notify subscribers |
| Week 9+ | ~2026-12-27 | _TBD_ | Candidate: student exit/transition (Mermaid Flow 6 — omit the shared-password detail as internal/sensitive) |

---

## Notes

- **Visual flow charts:** posts can now use the opt-in `visualFlow` block (labelled boxes +
  arrows), rendered by `api/blog/post.js` and styled in `website/css/main.css`. Use it only
  where a sequence benefits from a visual; the numbered `flowDiagram` block stays for simple
  step lists. Week 6 is the first post to use it. (Schema lives in `studio/schemaTypes/visualFlow.ts`;
  deploy the Studio with `npx sanity deploy` to edit these blocks in the Studio UI.)
- Open question for Ita: should this series get a full plan file like the Risk Register one
  (multi-post arc), or stay a lighter rolling tracker?
