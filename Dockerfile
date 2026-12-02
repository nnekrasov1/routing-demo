FROM python:3.12-slim
WORKDIR /app
COPY src/ /app/src/
CMD ["python", "src/rank_routes.py"]
