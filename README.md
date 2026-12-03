# spriteCloud test automation assignment

[![Tests](https://github.com/PeterChebanov/spriteCloud-assignment/actions/workflows/tests.yml/badge.svg)](https://github.com/PeterChebanov/spriteCloud-assignment/actions/workflows/tests.yml)
[![Allure report](https://img.shields.io/badge/Allure_report-open-orange)](https://peterchebanov.github.io/spriteCloud-assignment/)
[![Run tests](https://img.shields.io/badge/Run_tests-comment_%2Frun--tests-blue)](https://github.com/PeterChebanov/spriteCloud-assignment/issues/1)

UI tests for [saucedemo.com](https://www.saucedemo.com) and API tests for [dummyjson.com](https://dummyjson.com).
Python 3.14 · pytest · Playwright · httpx · pydantic · Allure.

**Latest Allure report: [peterchebanov.github.io/spriteCloud-assignment](https://peterchebanov.github.io/spriteCloud-assignment/)**

## How to run

I made 3 ways to run the tests, for your convenience.

### 1. Docker Compose — the simplest local run

Needs only Docker. First create `.env` in the project root: copy `.env.example` (public demo passwords)
or use the `.env` file provided with the submission.
```bash
cp .env.example .env                              # skip if you use the provided .env
docker compose run --rm --build tests             # all tests
docker compose run --rm --build tests -m api      # extra arguments go to pytest: -m unit / api / ui
```
Raw results land in `allure-results/`. To view them as a report (needs Node.js):
`npx allure@3.33.0 generate allure-results && npx allure@3.33.0 open allure-report`

### 2. GitHub Actions — run the pipeline without any setup

Since you are not collaborators of this repository, GitHub does not show you the *Run workflow* button.
So I added a command you can post as an issue comment:

1. Open **[issue #1](https://github.com/PeterChebanov/spriteCloud-assignment/issues/1)** and comment `/run-tests`.
2. Within ~10 seconds a 🚀 reaction and a reply with a link to the run appear.
3. The run takes ~2 minutes; when it finishes, the latest report above is updated. Find report here: https://peterchebanov.github.io/spriteCloud-assignment/

The command works only in issues with the `run-tests` label and always runs the code from `main`.
You can also browse **[all previous runs](https://github.com/PeterChebanov/spriteCloud-assignment/actions)**:
the pipeline runs on every push to `main`, on pull requests and nightly.
Each run keeps its own report as the `allure-report` artifact.

### 3. Locally with Python

Needs [uv](https://docs.astral.sh/uv/getting-started/installation/) (installs Python 3.14 itself) and Node.js for the report.
```bash
uv sync
uv run playwright install chromium
cp .env.example .env

uv run pytest                                  # all tests
uv run pytest -m api                           # API only
uv run pytest -m ui --headed --slowmo 1000     # UI in a visible browser, 1 s between actions

uv run pytest --alluredir=allure-results
npx allure@3.33.0 generate allure-results && npx allure@3.33.0 open allure-report
```

## What is tested

35 tests: 4 UI, 9 API and 22 unit tests of the framework itself (secret masking, logging, HTTP client, models, price maths).

| Area | Test | Key checks |
|---|---|---|
| UI | Checkout with 3 products | cart badge; cart and overview list the same items and prices; subtotal, 8% tax and total; confirmation |
| UI | Sort by name Z→A | selected option; names equal the initial list sorted in reverse |
| UI | Locked-out user cannot log in | exact error; both inputs marked; still on the login page |
| UI | Wrong password is rejected | exact error; both inputs marked; still on the login page |
| API | Login returns tokens | 200; schema; username; both tokens are different JWTs |
| API | Access token identifies the user | `/auth/me` returns the same user as the login |
| API | Product matches the catalog | 200; schema; catalog values; stock ⇔ availability status |
| API | Cart is created for the logged-in user | 201; 3 products in order; prices from `/products`; line and cart totals |
| API | Deleted cart is marked as deleted | 200; `isDeleted`; recent `deletedOn`; rest of the cart unchanged |
| API | Negative: wrong password | 400 with the exact error body |
| API | Negative: no access token | 401 with the exact error body |
| API | Negative: unknown product | 404 with the exact error body |
| API | Negative: cart for an unknown user | 404 with the exact error body |

## Architecture

Dependencies point inwards only: `tests → business → api / ui → core → config → domain`

| Layer | Responsibility |
|---|---|
| `domain` | test concepts with no dependencies: roles, products, order total maths |
| `config` | settings: env vars > `.env` > `environments/<TEST_ENV>.toml` |
| `core` | logging, secret masking, Allure helpers |
| `api` | HTTP transport, one client per dummyjson resource, pydantic models |
| `ui` | saucedemo page objects and components: locators and actions, no assertions |
| `business` | actors that log in as a role from config (a broken precondition is an error, not a failure) |
| `tests` | thin tests; the only place with assertions |

## Key decisions

- **Same command everywhere:** CI runs `docker compose run`, exactly what you run locally.
- **Secrets are masked** in logs and Allure attachments, because the report is public.
- **Stateless HTTP client that never checks status codes:** dummyjson sets tokens as cookies, and status checks belong to tests.
- **Money is `Decimal`:** the API returns binary floats such as `239.96999999999997`.
- **Retries only in CI** (`--reruns 2`): the shops are public sites; retries stay visible in the report.
- **Sync, not async:** the suite is short and runs in parallel with pytest-xdist; async would add complexity for no gain.

## Debugging

- Watch the browser: `--headed --slowmo 1000`, or step by step with `PWDEBUG=1 uv run pytest -m ui`
- Failed UI test → full-page screenshot in Allure; every API call → masked request and response in Allure
- More logs: `LOGGING__LEVEL=DEBUG uv run pytest`

See also [ASSUMPTIONS.md](ASSUMPTIONS.md) and [AI_USAGE.md](AI_USAGE.md).
