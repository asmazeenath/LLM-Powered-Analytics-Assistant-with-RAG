import os 
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR,"data")
LLM_DIR  = os.path.join(BASE_DIR,"llm")
SRC_DIR  = os.path.join(BASE_DIR,"src")
SQL_DIR  = os.path.join(BASE_DIR,"sql")

FAISS_COLLOECTION_NAME = "rag-analytics=assistant"

LLM = "GPT-4"
MAX_TOKENS = "124"

TOP_K_RESULT = 5
CHUNK_SIZE = 200