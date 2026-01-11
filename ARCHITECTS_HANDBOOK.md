# Architect's Handbook

## Purpose
This handbook captures the principles and operating playbook required to maintain and evolve the mastery-journey repository as a stable, teachable, and renewable knowledge system.

## 🎯 Learning Outcomes
By studying this handbook, an architect will be able to:
- Describe the knowledge architecture and why each section exists
- Run the quarterly ritual and harvest outcomes
- Apply templates and checks when adding new content
- Make safe, compatible changes to the system

## Principles / Framework
- Repository-as-curriculum: treat each folder as a module with explicit outcomes.
- Template-first: ship artifacts through templates to guarantee consistency and discoverability.
- Freshness & Rituals: capture a freshness status on each artifact and schedule recurring reviews.
- Decision logs: every non-trivial choice is recorded with rationale and date.
- Small, reviewable changes: prefer many small PRs and retroactive decisions recorded in the log.

---

## Quarterly Ritual Process (How we actually run it)
1. Trigger: automated GH issue (or calendar reminder) on day 11 of Jan/Apr/Jul/Oct. See `.github/workflows/quarterly-review.yml` and `automation/quarterly-review.ics`.
2. Owners run: review `Freshness Status` fields across content, capture changes, and update `QUARTERLY_EVOLUTION_REPORT_2025-Q1.md`.
3. Actions: prune stale content, refresh learning outcomes, add new projects, and update templates where needed.
4. Post-ritual: write a short `Quarterly Notes` entry and link to relevant PRs.

---

## README Template (with rationale)
Use this template whenever you create a new module-level README.

```
# [Module title]

## Purpose
One brief paragraph describing WHY this folder exists.

## 🎯 Learning Outcomes
By completing this module, you'll be able to:
- [Outcome 1]
- [Outcome 2]
- [Outcome 3]

## Structure
- Quick list of important files and why they live here.

## Freshness Status
- Last reviewed: YYYY-MM-DD
- Next review: YYYY-MM-DD (auto / manual)

## How to contribute
- Add files using the templates in `/templates`
- Tag PRs with `content:added` and reference the related learning outcomes
```

Rationale: The Learning Outcomes come first so the artifact reads like a mini-course: purpose → outcomes → structure → freshness → contribution guidance.

---

## Decision Log
- 2025-01-11: Adopted template-first approach and added 'Freshness Status' field (reason: enforce periodic review and teach the ritual). — Author: current-architect.
- Add future entries here: short, dated, and linked to PRs.

---

## Common Patterns & Anti-Patterns
Patterns:
- Template-first authoring
- Explicit outcomes
- Short, example-driven README sections

Anti-patterns:
- Unlabeled notes (without clear outcomes)
- Large monolithic files containing unrelated topics
- Changing structure without logging the decision

---

## Automation & Triggers
- `.github/workflows/quarterly-review.yml` — creates quarterly GitHub issues on schedule with the ritual template.
- `automation/quarterly-review.ics` — calendar import for the 11th day of every quarter starting April 11, 2025.

---

## Onboarding Checklist for New Architects
- Read this handbook
- Run the quarterly action locally and inspect the generated issue
- Review `templates/quarterly-ritual-template.md` and `templates/new-content-checklist.md`
- Create a small PR applying the README template to an existing folder to practice

---

## Preservation Rules (What to never break)
- Never remove the `Freshness Status` section on existing artifacts
- Never change the core README template without recording a decision in the Decision Log
- Keep module README files focused on outcomes and structure

---

## How to evolve the system safely
- Propose changes as small PRs
- Add a Decision Log entry in this file explaining the intended improvement and metrics
- Run the quarterly ritual after making structural changes to validate migration

---

## Contacts
- Maintainers: leave links to GitHub usernames or team channels here.

---

*This handbook is intentionally short and actionable — link to a decision or PR when you add new content.*
