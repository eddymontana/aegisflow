import os
import threading
from typing import Optional
from dotenv import load_dotenv
from google import genai

# Load environment variables from the root .env file
load_dotenv()

# FORCE HTTPX AND OTHER CLIENTS TO IGNORE GHOST LOCAL PROXIES
os.environ["HTTP_PROXY"] = ""
os.environ["HTTPS_PROXY"] = ""
os.environ["http_proxy"] = ""
os.environ["https_proxy"] = ""

# =====================================================================
# THREAD-SAFE CLIENT INITIALIZATION LAYER (Enterprise Singleton Pattern)
# =====================================================================

_client_lock = threading.Lock()
_global_client_instance: Optional[genai.Client] = None

def get_genai_client() -> genai.Client:
    """
    Returns a thread-safe, cached singleton instance of the Google GenAI Client.
    Guarantees connection pool recycling across concurrent async agent loops.
    """
    global _global_client_instance
    
    if _global_client_instance is None:
        with _client_lock:
            # Double-checked locking pattern to avoid race conditions
            if _global_client_instance is None:
                api_key = os.getenv("GEMINI_API_KEY")
                if not api_key:
                    raise KeyError(
                        "CRITICAL CONFIGURATION ERROR: 'GEMINI_API_KEY' not found in system environment. "
                        "Please verify your local root .env file setup."
                    )
                # Instantiating the official google-genai client structure
                _global_client_instance = genai.Client(api_key=api_key)
                
    return _global_client_instance

# Export the active client directly to maintain clean API contracts with agent_graph.py
client = get_genai_client()