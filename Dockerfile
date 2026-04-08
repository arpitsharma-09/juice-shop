FROM python:3.8

ENV SECRET_KEY="docker_secret"

COPY . /app
WORKDIR /app

RUN pip install flask

EXPOSE 5000

CMD ["python", "backend/app.py"]