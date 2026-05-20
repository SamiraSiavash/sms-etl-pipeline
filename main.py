import os
import string

import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
from pymongo import MongoClient
from dotenv import load_dotenv

# -------------------------------
# Load Environment Variables
# -------------------------------
load_dotenv()

# -------------------------------
#   Path
# -------------------------------
DATA_PATH = "Datasets/SMSSpamCollection"

# -------------------------------
#   PostgreSQL
# -------------------------------
POSTGRES_DATABASE = os.getenv("POSTGRES_DATABASE")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")

connection_string = (
    f"dbname={POSTGRES_DATABASE} "
    f"user={POSTGRES_USER} "
    f"password={POSTGRES_PASSWORD} "
    f"host={POSTGRES_HOST} "
    f"port={POSTGRES_PORT}"
)

# -------------------------------
#   MongoDB
# -------------------------------
MONGO_URI = os.getenv("MONGO_URI")
mongo_client = MongoClient(MONGO_URI)
mongo_database = mongo_client["sms"]
sms_collection = mongo_database["spam_messages"]


# -------------------------------
#   Functions
# -------------------------------
def text_process(msg: str) -> str:
    return ''.join(char for char in msg if char not in string.punctuation)


def clean_data():
    df = pd.read_csv(DATA_PATH, names=['label', 'message'], sep="\t")
    df['message_length'] = df['message'].apply(len)
    df['clean_message'] = df['message'].apply(text_process)
    result = df[['label', 'clean_message', 'message_length']]
    ham_result = result.query('label == "ham"')
    spam_result = result.query('label == "spam"')
    return ham_result, spam_result


def create_table():
    try:
        with psycopg2.connect(connection_string) as conn:
            cur = conn.cursor()
            cur.execute("DROP TABLE IF EXISTS sms CASCADE;")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS sms (
                        id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                        label TEXT NOT NULL,
                        clean_message TEXT,
                        message_length INT
                    );
            """)

    except Exception as ex:
        print(f"Error creating table: {ex}")


def save_to_postgre_db(ham_df: pd.DataFrame) -> None:
    records = list(
        ham_df[
            ["label", "clean_message", "message_length"]
        ].itertuples(index=False, name=None)
    )

    insert_query = """
        INSERT INTO sms (
            label,
            clean_message,
            message_length
        )
        VALUES %s
    """

    try:
        with psycopg2.connect(connection_string) as con:
            with con.cursor() as cur:
                execute_values(
                    cur,
                    insert_query,
                    records
                )

            con.commit()

    except Exception as ex:
        print(f"Error saving to PostgreSQL: {ex}")


def save_to_mongo_db(spam_df: pd.DataFrame) -> None:
    records = spam_df.to_dict(orient="records")

    try:
        if records:
            sms_collection.insert_many(records)

    except Exception as ex:
        print(f"Error saving to MongoDB: {ex}")


# -------------------------------
#   Main program
# -------------------------------
if __name__ == "__main__":
    create_table()
    ham_messages, spam_messages = clean_data()
    save_to_postgre_db(ham_messages)
    save_to_mongo_db(spam_messages)
    print("Data pipeline executed successfully.")
