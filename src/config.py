import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from the root .env file
load_dotenv()

# FORCE HTTPX AND OTHER CLIENTS TO IGNORE GHOST LOCAL PROXIES
os.environ["HTTP_PROXY"] = ""
os.environ["HTTPS_PROXY"] = ""
os.environ["http_proxy"] = ""
os.environ["https_proxy"] = ""

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "CRITICAL ERROR: GEMINI_API_KEY is missing from your environment configuration. "
        "Please check your root .env file."
    )

# Initialize standard client simply - the proxy overrides above handle the socket layer natively
client = genai.Client(api_key=GEMINI_API_KEY)
