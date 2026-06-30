FROM python:3.12-slim
LABEL maintainer="Matej Zezula"
LABEL project="Matej AI Core"
LABEL version="0.1.0"

WORKDIR /app

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY app /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
