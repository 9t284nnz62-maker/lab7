FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock ./

COPY README.md ./README.original.md
RUN python -c "from pathlib import Path; p = Path('README.original.md'); b = p.read_bytes(); Path('README.md').write_text(b.decode('utf-8') if b'\xd3' not in b else b.decode('cp1251'), encoding='utf-8')"

COPY src/ ./src/

RUN pdm config python.use_venv true \
    && pdm config venv.in_project true \
    && pdm install --prod --no-editable

RUN .venv/bin/python -m ensurepip \
    && .venv/bin/python -m pip install --no-cache-dir "psycopg[binary]"

EXPOSE 8080

ENTRYPOINT ["/app/.venv/bin/python", "-m", "user_backend"]
