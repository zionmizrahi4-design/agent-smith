"""Central config, loaded from .env. Provided plumbing."""
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL = os.getenv("MODEL", "openrouter/free")
TARGET_URL = os.getenv("TARGET_URL", "http://127.0.0.1:8080")
MAX_STEPS = int(os.getenv("MAX_STEPS", "25"))

# The agent may only talk to a target on the local machine.
ALLOWED_HOSTS = {"127.0.0.1", "localhost"}
