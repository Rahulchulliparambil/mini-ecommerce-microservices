# --------------------------------------------------------------
# Kubernetes manifest for Mini E-Commerce Application
# Developed by Group 12 - BITS Pilani WILP
# Authors: Rahul Krishnan C, Sutapa Sinha, Uzma Shakeel
# Date: 2025-11-06
# --------------------------------------------------------------
FROM python:3.11-slim
WORKDIR /app
COPY app/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
RUN mkdir -p /data
EXPOSE 8001
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8001"]
