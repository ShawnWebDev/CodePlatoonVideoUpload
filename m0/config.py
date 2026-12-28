
import os

from dotenv import load_dotenv

load_dotenv()

# this give full authority to modify channel, may want to scope .update and .read only
YOUTUBE_AUTH_SCOPES = ["https://www.googleapis.com/auth/youtube"]
# os.environ.get(env variable, default value)
CLIENT_SECRET_FILE = os.environ.get("YOUTUBE_CLIENT_SECRET_FILE", "test_creds.json")
TOKEN_FILE_LOCATION = os.environ.get("YOUTUBE_TOKEN_FILE", "token.json")
TOKEN_JSON = os.environ.get("YOUTUBE_TOKEN_JSON")  # None unless set
AUTH_PORT = int(os.environ.get("YOUTUBE_AUTH_PORT", "8080"))
