from langfuse import Langfuse
from config import settings

langfuse = Langfuse(
    secret_key=settings.LANGFUSE_SECRET_KEY,
    public_key=settings.LANGFUSE_PUBLIC_KEY,
    host=settings.LANGFUSE_BASE_URL
)

def test_connection():

    if langfuse.auth_check():
        print("Langfuse connected successfully!")
    else:
        print("Langfuse authentication failed!")