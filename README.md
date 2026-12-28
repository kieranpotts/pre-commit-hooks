# pre-commit-hooks

<!-- Agents MUST read `./AGENTS.md`. This document is primarily for humans. -->

Reusable hook configurations for the [pre-commit](https://pre-commit.com/) framework.

## Available hooks

- **`validate-commit-message`** — Validates that commit messages follow the format `<type>: <description>[ - <flag>]`, where `<type>` is one of the allowed revision types. See [commit message rules](#commit-message-rules).

## Usage

Reference this repository in your project's `.pre-commit-config.yaml`:

```yaml
default_install_hook_types: [pre-commit, commit-msg]

repos:
  - repo: https://github.com/kieranpotts/pre-commit-hooks
    rev: <version>
    hooks:
      - id: validate-commit-message
```

Replace `<version>` with a tag or commit SHA from this repository.

You will need to install the [pre-commit](https://pre-commit.com) framework on any system where you want to run pre-commit checks. You need only to run the following command once to install pre-commit system-wide:

```bash
pipx install pre-commit
```

Then install the pre-commit hooks in every local repository where you want pre-commit checks to be run. That includes this repository – it eats its own dog food, consuming the same hooks it shares with other repositories.

```bash
pre-commit install
```

This installs all hook types declared in `.pre-commit-config.yaml` (`pre-commit`, `commit-msg`).

## Commit message rules

The `validate-commit-message` hook enforces these rules:

- The description starts with a lowercase letter or a digit. It contains only lowercase letters, digits, spaces, and common punctuation: `` ` ' " - . , : ; / ( ) # + * _ & % = < > @ ``. It does not end with a period.
- The flag, if there is one, is `BREAKING`, `INCOMPAT`, `WIP`, `TEMPORARY`, or `EXPERIMENT`.
- There is no Conventional Commits scope or `!`, as in `fix(parser)!: …`.
- The subject line is at most 72 characters. The hook prints a warning above 50.
- A blank line separates the subject from the body.
- There are no trailers, eg. `Closes: #123` or `Co-Authored-By: …`.

`version` descriptions may include uppercase letters, eg. `version: 1.0.0-RC.1`. For `merge` and `revert` messages, only the type and the first character of the description are checked.

To permit additional flags in a project, use the `--allow-flag` argument:

```yaml
      - id: validate-commit-message
        args: [--allow-flag=DRAFT]
```

-----

Copyright © 2020-present Kieran Potts, [MIT license](./LICENSE.txt)
