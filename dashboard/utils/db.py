import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load .env from project root
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

load_dotenv(os.path.join(ROOT_DIR, ".env"))


def get_connection():

    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")
    username = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")

    connection_string = (
        f"mysql+pymysql://{username}:{password}"
        f"@{host}:{port}/{database}"
    )

    engine = create_engine(connection_string)

    return engine


def fetch_data(query, params=None):

    engine = get_connection()

    with engine.connect() as connection:

        df = pd.read_sql(
            text(query),
            connection,
            params=params
        )

    return df

def execute_query(query, params=None):
    engine = get_connection()

    with engine.begin() as connection:
        result = connection.execute(
            text(query),
            params or {}
        )

        return result.rowcount