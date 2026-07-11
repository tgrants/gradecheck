# Conventional Commits

This repository adheres to the [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) specification.
This section explains how the specification is used in this project and provides a few examples.
If you're not already familiar with Conventional Commits, we recommend reading the full specification first.

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

## Types

- Changes relevant to the API or UI:
	- `feat` Commits that add, adjust or remove a feature to/of/from the API or UI
	- `fix` Commits that fix an API or UI bug of a preceded `feat` commit
- `refactor` Commits that rewrite or restructure code without altering API or UI behavior
	- `perf` Commits are special type of `refactor` commits that specifically improve performance
- `style` Commits that address code style (e.g., white-space, formatting, missing semi-colons) and do not affect application behavior
- `test` Commits that add missing tests or correct existing ones
- `docs` Commits that exclusively affect documentation
- `build` Commits that affect build-related components such as build tools, dependencies, project version
- `ops` Commits that affect operational aspects like infrastructure (IaC), deployment scripts, CI/CD pipelines, backups, monitoring, or recovery procedures
- `chore` Commits that represent miscellaneous and maintenance tasks
