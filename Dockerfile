FROM apache/airflow:3.4.0-python3.14

ENV PYTHONPATH="/opt/airflow:${PYTHONPATH}"

COPY requirements.txt /

RUN uv pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r /requirements.txt