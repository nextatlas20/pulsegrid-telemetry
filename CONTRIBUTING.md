# Contributing

1. Branch from `main`; release work happens on `release/<minor>`.
2. Keep commit subjects in conventional-commit form: `type(scope): summary (#pr)`.
3. Changelog entries are generated from commit history, never written by hand
   except by the release commit itself. See `docs/changelog-policy.md`.
4. Run `pytest` before opening a pull request.
