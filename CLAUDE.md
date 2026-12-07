# django-survey-monkey

A small reusable Django app (`survey_monkey`) that wraps the SurveyMonkey v3 REST API: it exposes read-only DRF endpoints for listing surveys and fetching survey details, and a `SurveyMonkeyService` client for the host project. Packaged as a wheel/sdist (`dist/`) and installed into other Django projects (built for an OHID/PHE client). It has no models, no deployment and no environments of its own.

## Specification — split layout

Detailed sections live under `.claude/docs/` and are linked below. Claude
loads each linked file when the topic comes up; if you're editing one, do it
in place (don't duplicate content back into this file).

- **Architecture** — components, boundaries, data flow → [`.claude/docs/architecture.md`](.claude/docs/architecture.md)
- **Conventions & patterns** — naming, file layout, error handling, logging, testing → [`.claude/docs/conventions.md`](.claude/docs/conventions.md)
- **Key decisions** — ADR-lite: what was chosen, why, what was rejected → [`.claude/docs/decisions.md`](.claude/docs/decisions.md)
- **Common tasks** — runbooks for the recurring jobs → [`.claude/docs/common-tasks.md`](.claude/docs/common-tasks.md)
- **Gotchas** — traps, surprises, anti-patterns to avoid → [`.claude/docs/gotchas.md`](.claude/docs/gotchas.md)
- **External integrations** — third-party APIs / SDKs the project depends on → [`.claude/docs/integrations/README.md`](.claude/docs/integrations/README.md)

## How to use this layout

- **Reading** — start with `architecture.md` for orientation, then dip into the section that fits the task. Each section file stands on its own; cross-link with relative paths when sections reference each other.
- **Editing** — change the relevant section file directly. Keep this index thin: add a new bullet only when a whole new section appears (rare).
- **Stale beats missing** — if a section has drifted from reality, mark the drifted bullet `> ⚠ DRIFTED: …` rather than silently leaving lies in place. `/hai5-jira-mr` proposes section updates from diffs to keep the spec honest.

## Project metadata

- **Stack detected by H-AI-5**: python
- **Jira project**: _none (no access)_
- **GitLab group**: _n/a (origin is GitHub `WSW-FLP-UK-Dev/ohid-surveymonkey`)_
- **Operating model**: 3 — client's process · **Risk profile**: standard
- **Spec layout version**: 0.5.0 (split into `.claude/docs/`)
