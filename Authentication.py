"""
This file demonstrates TikTok OAuth Authorization Code flow.
Due to regional and permission restrictions on TikTok Ads APIs,
live OAuth authorization is expected to fail.
This implementation exists to demonstrate OAuth understanding
and failure handling, not to gate agent execution.
"""

import os
from flask import Flask, redirect, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

CLIENT_ID = os.getenv("TIKTOK_CLIENT_ID")
CLIENT_SECRET = os.getenv("TIKTOK_CLIENT_SECRET")
REDIRECT_URI = os.getenv("TIKTOK_REDIRECT_URI")

AUTH_URL = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"

@app.route("/")
def login():
    auth_url = (
        f"{AUTH_URL}"
        f"?client_key={CLIENT_ID}"
        f"&scope=ads.read,ads.create,advertiser.read"
        f"&response_type=code"
        f"&redirect_uri={REDIRECT_URI}"
    )
    return redirect(auth_url)

@app.route("/callback")
def callback():
    error = request.args.get("error")
    if error:
        return jsonify({
            "type": "oauth_error",
            "explanation": "TikTok OAuth authorization failed.",
            "possible_causes": [
                "Ads permissions not approved",
                "Invalid or mismatched redirect URI",
                "Geo-restriction on TikTok Ads",
            ],
            "suggested_actions": [
                "Use mocked OAuth token for development",
                "Deploy backend in supported region",
                "Request Ads API access if available"
            ],
            "retry_possible": False
        }), 403

    code = request.args.get("code")
    if not code:
        return jsonify({
            "type": "oauth_error",
            "explanation": "Authorization code not received.",
            "retry_possible": False
        }), 400


if __name__ == "__main__":
    app.run(port=8000)
