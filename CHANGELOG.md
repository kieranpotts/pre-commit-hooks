# Changelog

## [Unreleased]

## [0.7.0] - 2026-12-29

- `validate-commit-message` hook allows trailers again, eg. `Closes: #123`,
  consistent with TS-9.

## [0.6.0] - 2026-12-28

- **Breaking:** `validate-commit-message` hook now also rejects:
  - Descriptions with uppercase letters, non-ASCII characters, or uncommon
    punctuation such as `!` and `?`.
  - Descriptions that end with a period.
  - Flags other than `BREAKING`, `INCOMPAT`, `WIP`, `TEMPORARY`, and
    `EXPERIMENT`.
  - Subject lines longer than 72 characters.
  - Bodies not separated from the subject by a blank line.
  - Trailers, eg. `Closes: #123` or `Co-Authored-By: …`.
- `merge` and `revert` messages are exempt from the new checks.
- Added a warning for subject lines longer than 50 characters.
- Added the `--allow-flag` argument, to permit additional flags.

## [0.5.0] - 2026-08-12

- Renamed `release` to `version` commit message type, consistent with TS-9.

## [0.4.0] - 2026-08-08

- Renamed `feature` to `behavior` commit message type, consistent with TS-9.
- Renamed `runtime` to `quality` commit message type, consistent with TS-9.

## [0.3.0] - 2026-08-08

- Renamed `performance` to `runtime` commit message type, consistent with TS-9.
- Added `create`, `update`, and `delete` commit message types, matching
  TS-9's extended revision types for non-executable content repositories.

## [0.2.0] - 2026-07-07

- Renamed `format` to `style` commit message type.
- Loosened commit message validation to allow numbers.

## [0.1.0] - 2026-05-20

- Updated `validate-commit-message` hook:
  - Removed `add:` prefix.
  - Removed `edit:` prefix.
  - Removed `remove:` prefix.
  - Removed `restructure:` prefix.

## [0.0.0] - 2026-05-14

- Added `validate-commit-message` hook.
