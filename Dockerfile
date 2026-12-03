FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_FROZEN=1 \
    UV_NO_DEV=1 \
    UV_PYTHON_DOWNLOADS=never \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

WORKDIR /app

# Playwright's bundled Node needs libatomic before it can install the browser and its libraries.
RUN apt-get update \
    && apt-get install --yes --no-install-recommends libatomic1 \
    && rm -rf /var/lib/apt/lists/*

# Dependencies and the browser first: these layers are rebuilt only when uv.lock changes.
COPY pyproject.toml uv.lock ./
RUN uv sync --no-install-project
RUN uv run --no-sync playwright install --with-deps chromium

COPY src ./src
COPY tests ./tests
COPY environments ./environments
# Editable install (uv default): settings.py finds environments/ relative to its own file.
RUN uv sync

# Results always go to allure-results; extra pytest arguments are appended at run time.
ENTRYPOINT ["uv", "run", "pytest", "--alluredir=allure-results"]
