# Fools

A CLI for all sorts of finance stuff.

## Setup

You will need uv to set up the project. You can install it manually or use mise
to automatically set things up via `mise install`.

After installing uv, run `uv sync --frozen` to install the required dependencies.
Alternatively you can use `mise restore` to install the dependencies instead.

## Tooling

Linters used are ruff, pyright, and mypy.
For testing, the project uses pytest.

There are various mise tasks that might be useful (e.g. `mise test`).
Run `mise t` to get a full list of the tasks.

## Features

There are all sorts of finance-related tools such as compounding investment and
debt calculators.
The CLI can also create plots in the command line for stuff like investment
projections.
