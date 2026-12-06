# Technical Audit — LibraryProjectPython

_Audit date: 2026-12-06 · Scope: Phase 3.5_

## Initial condition
**The GitHub version did not work.** `library.py`, `main.py` and `media.py` were committed
as empty files (0 bytes). Only `test_library.py` and IDE settings (`.idea/`) had content, so
`python main.py` did nothing and the tests failed on import. The working code existed only
locally (`~/PycharmProjects/PythonProject`, plus an identical copy in `PythonProject 2`).

## Problems found
| # | Problem | Severity |
|---|---|---|
| 1 | Source files empty on GitHub, so the project could not run | Critical |
| 2 | **Tests destroyed user data.** `tearDown()` deleted `library_data.json` in the current folder, and `add_item()` in a test overwrote it with test items. Running the tests in the project folder wiped the real catalogue | High |
| 3 | IDs are "unique" in the prompt but not enforced: two items could share an ID, and `remove_item` then deleted whichever came first | Medium |
| 4 | `stats` dictionary kept separately from `inventory` and updated by hand, so it could drift (the old tests even overwrote it directly) | Low |
| 5 | A malformed data file (a missing key or unknown type) raised an uncaught `KeyError`. A corrupt JSON file was silently replaced on the next save, losing all data | Medium |
| 6 | Non-atomic save: a crash while writing could leave a truncated file. No UTF-8 encoding, so Kazakh/Russian titles depended on OS defaults | Low |
| 7 | Empty titles/authors accepted from the menu | Low |
| 8 | Serialisation logic duplicated in `save_data` / `load_data` with `isinstance` checks instead of polymorphism | Low |
| 9 | `.idea/` committed; no `.gitignore`, README or CI | Low |

## Fixes
* Restored the real source code from the local project into the repository.
* `LibraryManager(data_file=...)`: tests use a temporary directory and never touch real data.
* Duplicate IDs rejected in `add_item` and re-asked in the menu.
* `stats` is now a computed property (single source of truth).
* `to_dict()` on each class plus `item_from_dict()` (polymorphic serialisation).
* Atomic save (temp file + `os.replace`), UTF-8 with `ensure_ascii=False`.
* Corrupt file is renamed to `*.corrupt` instead of being overwritten.
* Non-empty text validation in the menu.
* `.idea/` removed, `.gitignore`, README and GitHub Actions added.

## Tests performed
`python -m unittest -v`: **11 tests pass**, up from 3, which previously could not even import.
They cover add, remove, missing ID, search (case-insensitive), duplicate ID, sorting,
persistence round-trip with Cyrillic text, corrupt file, missing field and polymorphism,
plus an end-to-end menu run with invalid input (letters, empty text, negative number, duplicate ID).

## Remaining limitations
* Single-user JSON storage; SQLite would be the next step for concurrent use.
* Local folders `~/PycharmProjects/PythonProject` and `PythonProject 2` are duplicates of
  this project; keep one clone of this repository instead.
