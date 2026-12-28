import json
import os

import config
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials


def load_credentials() -> Credentials:
    if config.TOKEN_JSON:
        info = json.loads(config.TOKEN_JSON)
        creds = Credentials.from_authorized_user_info(info, config.YOUTUBE_AUTH_SCOPES)
    elif os.path.exists(config.TOKEN_FILE_LOCATION):
        creds = Credentials.from_authorized_user_file(config.TOKEN_FILE_LOCATION, config.YOUTUBE_AUTH_SCOPES)
    else:
        raise FileNotFoundError(
            "No token found. Create one with get_google_token.py and set the location in environment or config!"
        )

    if not creds.valid:
        try:
            creds.refresh(Request())
        except RefreshError as e:
            print("YouTube token is expired or revoked. Try re-running get_google_token.py \n"
            f"(Google's error: {e})")

    return creds
