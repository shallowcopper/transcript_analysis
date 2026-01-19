import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

INPUT_CSV_PATH = "data/meeting_results_ds1.csv"
TRANSCRIPT_URL_COLUMN = "transcript_url"
OUTPUT_PATH = "outputs/questions_answers.json"