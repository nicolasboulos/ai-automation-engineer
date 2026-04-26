FROM python:3.11-slim

WORKDIR /app

RUN pip install pytest requests

COPY first_test.py .

CMD ["pytest", "first_test.py", "-v"]
