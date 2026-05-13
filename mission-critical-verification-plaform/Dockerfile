FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt pyproject.toml README.md ./
COPY mcverify ./mcverify
COPY tests ./tests
COPY configs ./configs

RUN python -m pip install --no-cache-dir -r requirements.txt

CMD ["python", "-m", "pytest", "-q"]
