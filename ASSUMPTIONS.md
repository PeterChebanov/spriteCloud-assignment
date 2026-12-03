# Assumptions

## How I read the assignment

- **Checkout with at least 2 items** → 3 products. The final price is validated by computing subtotal, tax and total independently (`OrderSummary` in `domain`) and comparing them with the overview page.
- **Sort by name Z→A** → the names after sorting must equal the names shown before sorting, reversed.
- **Failed login** → two cases: a locked-out user and a wrong password.
- **Cart for the same user id** → the id returned by logging in with the customer account.
- **DELETE** → `DELETE /carts/1`, a seeded cart: carts created through the API are not persisted (see below).
- **2 negative scenarios on 2 endpoints** → 4 scenarios on 4 endpoints.

## Facts about the applications

Verified against the live sites; the tests rely on them.

**saucedemo.com**
- Tax is 8% of the subtotal, rounded to cents. The site rounds with JavaScript `toFixed(2)` on binary floats; the tests use `Decimal` with half-up rounding. Both give the same result for the chosen products.
- All demo users share the password `secret_sauce` and have no email, so UI reports show the role and username only.
- Elements carry `data-test` attributes; the tests use them as test ids.
- Error texts: `Epic sadface: Sorry, this user has been locked out.` and `Epic sadface: Username and password do not match any user in this service`. A failed attempt adds the `error` class to both inputs.

**dummyjson.com**
- Writes are simulated: `POST /carts/add` and `DELETE /carts/{id}` return the result but change nothing. A deletion therefore cannot be confirmed by a later `GET`; the test compares the response with `GET` of the same cart instead.
- Login returns the tokens in the body and also sets them as cookies. The HTTP client clears cookies after every call, so each test controls authentication explicitly.
- Money values are binary floats (e.g. `239.96999999999997`); the tests compare them as `Decimal` rounded to cents.
- The cart line field differs by endpoint: `discountedPrice` from `POST /carts/add`, `discountedTotal` from `GET` and `DELETE`.
- Error responses: invalid login → 400 `Invalid credentials`; `/auth/me` without a token → 401 `Access Token is required`; unknown product → 404 `Product with id '0' not found`; cart for an unknown user → 404 `User with id '99999' not found`.

## Credentials

The demo passwords are published by the sites themselves, so `.env.example` contains the real values.
They are still kept out of the code: `.env` locally (git-ignored) and GitHub Secrets in CI.

## Environment

- Chromium only: the assignment does not ask for cross-browser testing.
- Tests run headless in Docker and CI; a visible browser is available locally.
- Both sites are public and shared, so CI retries a failed test up to 2 times.

## Out of scope / possible improvements

- Choose the test suite and environment when starting a run manually.
- Allure history between runs (trends, "failed last time" markers).
- A separate report per run on GitHub Pages, not only the latest one.
- Pin GitHub Actions to commit SHAs instead of version tags.
- Record a Playwright trace for failed UI tests.
- Cross-browser runs (Firefox, WebKit) as a CI matrix.
- Run lint in parallel with the tests to save ~20 seconds per pipeline.
