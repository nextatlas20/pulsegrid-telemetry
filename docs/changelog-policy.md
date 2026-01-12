# Changelog policy

`CHANGELOG.md` is assembled from the commit history of the branch being
released. The rules below are applied to every release; the 3.0.0 and 3.1.0
sections in `CHANGELOG.md` were produced with them.

## Range

A release `x.y.z` covers every commit reachable from the `vx.y.z` tag that is
not reachable from the previous release tag.

## Commits that are ignored

- merge commits (two or more parents);
- commits whose message body contains the trailer line `Changelog: skip`;
- commit types that are not in the table below (`chore`, `test`, `ci`, `build`,
  `style`).

## Type mapping

| commit type | section |
| --- | --- |
| `feat` | Added |
| `fix` | Fixed |
| `perf` | Changed |
| `refactor` | Changed |
| `docs` | Documentation |
| `deprecate` | Deprecated |
| `remove` | Removed |
| `security` | Security |

## Entry text

Entries are written as `- **scope**: description (#pr)`:

- `scope` is the conventional-commit scope, lowercased; commits without a scope
  use `general`;
- `description` is the subject with the `type(scope): ` prefix and the trailing
  ` (#pr)` removed;
- `#pr` is the pull request number carried in the subject.

## Ordering

Sections appear in this order, and empty sections are omitted:
Added, Changed, Deprecated, Removed, Fixed, Security, Documentation.

Inside a section, entries are sorted by scope ascending and then by pull request
number ascending.

## Version heading

`## [x.y.z] - YYYY-MM-DD`, with the release cut date, newest release first.
Everything already published stays untouched.
