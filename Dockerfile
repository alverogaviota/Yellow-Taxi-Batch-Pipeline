FROM apache/airflow:slim-3.4.1-python3.14

USER airflow

COPY --chown=airflow:root requirements.txt /requirements.txt

RUN uv pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r /requirements.txt 

COPY --chown=airflow:root dags/ /opt/airflow/dags
COPY --chown=airflow:root src/ /opt/airflow/src
COPY --chown=airflow:root sql/ /opt/airflow/sql