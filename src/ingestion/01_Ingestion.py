import os, logging, requests, duckdb
from dotenv import load_dotenv
load_dotenv()

# Logger config
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("Data Ingestion")

DATABASE_URL = os.environ["AIRFLOW_CONN_POSTGRES_DEFAULT"]   
FILE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2026-01.parquet"
OUTPUT_PATH = "data-1.parquet"    

# File Ingestion
def ingestion():
    try:
        logger.info(f"Downloading Data...")

        # HTTP Requests to batch download large parquet file
        with requests.get(FILE_URL, stream=True) as response:
            if response.status_code == 200:
                with open(OUTPUT_PATH, "wb") as file:
                    for chunk in response.iter_content(chunk_size=8192):
                        file.write(chunk)
            else:
                response.raise_for_status()
            
        logger.info(f"Batch Download Complete.")

    except requests.exceptions.RequestException as e:
        logger.error(f"Batch Download Error: {e}")   

if __name__ == "__main__":
    try:
        ingestion()
    except Exception as e:
        logger.error(f"Ingestion Error: {e}")