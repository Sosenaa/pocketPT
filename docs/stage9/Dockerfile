FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY backend ./backend
COPY scripts ./scripts
COPY docs/fixtures ./docs/fixtures
COPY docs/baselines ./docs/baselines
COPY docs/COACHING_AUDIT_2026-12-08.md ./docs/COACHING_AUDIT_2026-12-08.md
ENV PYTHONDONTWRITEBYTECODE=1
CMD ["sh", "-c", "python -B backend/test_private_alpha.py linux-private-alpha && python -B scripts/stage9_verify.py linux-legacy"]
