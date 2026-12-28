"""
Writes and saves a JSON to the specified location put in the config as TOKEN_FILE_LOCATION.
The config grabs the environment variable: YOUTUBE_TOKEN_FILE.
Only needs to run once, unless the token gets invalidated for some reason.
"""


import config
from google_auth_oauthlib.flow import InstalledAppFlow

flow = InstalledAppFlow.from_client_secrets_file(config.CLIENT_SECRET_FILE, config.YOUTUBE_AUTH_SCOPES)
# opens browser for the Google Oauth sign-in
creds = flow.run_local_server(port=config.AUTH_PORT)
# writes auth token as json file
with open(config.TOKEN_FILE_LOCATION, "w") as f:
    f.write(creds.to_json())

print("\n--- Token Saved ---")
