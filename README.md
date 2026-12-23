# Self-hosted apps, 2022 to 2026

What became of the 1,178 apps on the [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted-data) list of 29 April 2022, checked on 23 December 2026.

Of the 979 with their code on GitHub, 636 (65%) are still being worked on, 21 moved or were renamed, and 322 (33%) have stopped.

## `apps-2022.csv`

| Column | Meaning |
|---|---|
| `name`, `category`, `platforms` | As listed in April 2022 (first category only) |
| `state` | `active`, `moved`, `no commit for a year`, `archived`, `deleted or private`, or `not on GitHub` (not checked) |
| `still_listed` | 1 if the app is on the list of 14 December 2026 |
| `repo`, `last_commit`, `stars` | From GitHub on 23 December 2026. `last_commit` is the default branch |

`active` means a commit on the default branch since 23 December 2025, or a person's commit on another branch. "Stopped" is archived, deleted or no commit for a year. It doesn't mean the app is broken.

## Limits

- Moves were found from the current list and from notes on each project's page, so a few may be missed.
- Some active apps may only have commits from dependency bots.
- The scripts in `scripts/` read snapshots of the list saved as `then.json` and `now.json`.

If an app has the wrong state, please open an issue.

The article: https://scriptxeno.github.io/posts/self-hosted-apps-no-longer-maintained/ (from 16 February 2027)

## Licence

Code MIT. The data builds on awesome-selfhosted-data by its [authors](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/AUTHORS) (CC BY-SA 3.0), changed by adding each app's state, and is shared under CC BY-SA 4.0. Please also credit "ScriptXeno, Self-hosted apps 2022 to 2026" and link the article.
