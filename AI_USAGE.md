# AI usage

I used Claude (Anthropic) as an assistant throughout this assignment.

## What the assistant did

- Discussed architecture options and their trade-offs with me.
- Drafted code, tests, Docker and CI configuration, one small step at a time.
- Checked facts against the live applications (dummyjson responses, the saucedemo JavaScript bundle for tax rounding and error texts).
- Reviewed code and drafted the documentation.
- Made some of the commits on my instruction, under my name.

## What I did

- Made the architectural decisions: the layers and their dependency direction, composition for API clients, actors as the business layer, no async, Docker Compose as the single run command in CI.
- Wrote part of the code by hand and reviewed every change before it was committed.
- Simplified or rejected suggestions where they added no value, for example wrappers that only renamed a call, passing every API client through the actor, module docstrings, and manual run options nobody outside the repository could use.
- Ran every step myself: ruff, ty and pytest locally, the UI tests in a real browser, Docker on my machine, and the pipeline on GitHub.

Every fact the tests rely on is listed in [ASSUMPTIONS.md](ASSUMPTIONS.md) and was verified against the live sites.
