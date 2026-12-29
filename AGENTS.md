# pre-commit-hooks

Reusable hook configurations for the [pre-commit](https://pre-commit.com/)
framework, published so other repositories can reference them in their
`.pre-commit-config.yaml`. This repository eats its own dog food. It installs
and runs the same hooks it distributes.

> [!IMPORTANT]
> The capitalized words REQUIRED, MUST, MUST NOT, RECOMMENDED, SHOULD,
> SHOULD NOT, OPTIONAL, and MAY are to be interpreted as described in
> [IETF RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).

## Tech stack

- **Python 3** (`hooks/validate_commit_message.py`), run by pre-commit as a
  `language: script` hook. No external Python dependencies.

- The [**pre-commit**](https://pre-commit.com/) framework itself, installed
  via `pipx`.

## Project structure

- [**hooks/validate_commit_message.py**](./hooks/validate_commit_message.py) —
  Validates that a commit message matches `<type>: <description>[ - <flag>]`,
  and checks its characters, length, and layout. `<type>` is one of the
  revision types defined in TS-9 (eg. `behavior`, `chore`, `fix`) plus the
  extended set for non-executable content repositories (`create`, `update`,
  `delete`).

- [**test/**](./test/) — Tests for the hook, using only the standard library.

- [**.pre-commit-hooks.yaml**](./.pre-commit-hooks.yaml) — The hook manifest
  consumed by downstream repositories — declares the `validate-commit-message`
  hook ID, entry point, and `commit-msg` stage.

- [**.pre-commit-config.yaml**](./.pre-commit-config.yaml) — This repository's
  own pre-commit config, referencing the hooks it defines.

- [**CHANGELOG.md**](./CHANGELOG.md) — Records changes to the hooks per version,
  including breaking changes to the commit-message format (eg. renamed/removed
  type prefixes).

## Tools

- **`make test`** — Run the tests.

- **`make version`** — Tag a release point. Interactive. Moves the
  `CHANGELOG.md` "Unreleased" entries under the new version, commits, and
  creates an annotated tag, without pushing.

- **`make format`** — Format the Markdown files, in place. To format only some
  files, run `./run/format <file>...` directly.

## Rules

- MUST update `VALID_TYPES` in `hooks/validate_commit_message.py` and
  `CHANGELOG.md` together — the list is the single source-of-truth for
  allowed commit types and any change to it is a breaking change for every
  downstream consumer pinned to this hook.

- MUST tag a new version (`rev:` in consumers' configs) after any change to
  `hooks/` or `.pre-commit-hooks.yaml`, and record it in `CHANGELOG.md`.

- SHOULD run `pre-commit install` locally so commits in this repository are
  validated by the same hook it ships.

- Agents SHOULD use `tmp/` at the repository root as their scratchpad. Create
  the directory as needed. Git ignores its contents.

## References

The following technical standards (TS) govern this project. Fetch and ingest
the relevant standards as-and-when required for the task at hand.

- [**TS-9: Version Control**](https://kieranpotts.com/standards/009/AGENTS.md)
- [**TS-11: Versioning**](https://kieranpotts.com/standards/011/AGENTS.md)
- [**TS-35: Python**](https://kieranpotts.com/standards/035/AGENTS.md)
