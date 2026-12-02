
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# API configuration
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://dummyjson.com"
)

API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

API_PAGE_LIMIT = int(os.getenv("API_PAGE_LIMIT", "30"))

# API endpoints
PRODUCTS_ENDPOINT = "/products"
USERS_ENDPOINT = "/users"
CARTS_ENDPOINT = "/carts"
