FROM python:3.10-slim
WORKDIR /app
COPY src/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src/scoring ./scoring
ENV MODEL_PATH=/app/model/model.pkl
EXPOSE 5000
ENTRYPOINT ["python", "scoring/app.py"]
