from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_agent(system_prompt, user_prompt):
    """
    ConversationalAdAgent:
    Uses an LLM to generate natural-language questions for the user.
    This agent is used only for conversation, not for validation or API reasoning.
    """
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}],temperature=0)
    
    return response.choices[0].message.content

PROMPT = """You are an AI Ads Agent for TikTok Ads.

Rules:
- Collect ad inputs step-by-step
- Enforce business rules strictly
- Never fabricate IDs
- Always produce structured JSON
- Separate conversation from payload generation
- Explain failures clearly with corrective actions

Business Constraints:
- campaign_name: required, min 3 chars
- objective: Traffic | Conversions
- ad_text: max 100 chars
- CTA: required
- music rules enforced BEFORE submission

You must never submit invalid payloads.
"""

class AdValidator:
    """
    AdValidationAgent:
    Enforces deterministic business rules for TikTok Ads creation.
    """
    @staticmethod
    def validate_basic(data):
        if len(data["campaign_name"]) < 3:
            return False, "Campaign name must be at least 3 characters"

        if data["objective"] not in ["Traffic", "Conversions"]:
            return False, "Objective must be Traffic or Conversions"

        if len(data["ad_text"]) > 100:
            return False, "Ad text exceeds 100 characters"

        return True, None

    @staticmethod
    def validate_music(data):
        if data["music_option"] == "none":
            if data["objective"] == "Conversions":
                return False, "Music is required for Conversion campaigns"

        return True, None

class FailureDecision:
    def __init__(self, explanation, action, retry_allowed):
        self.explanation = explanation
        self.action = action
        self.retry_allowed = retry_allowed

def api_failure(error):
    """
    ApiFailureReasoningAgent:
    Converts TikTok Ads API errors into clear explanations,
    corrective actions, and retry decisions.
    """
    code = error.get("code")
    message = error.get("message", "")

    if code == 403 and "geo" in message.lower():
        return FailureDecision(
            explanation=(
                "TikTok Ads API blocked this request due to regional restrictions. "
                "Ad creation is not permitted from your current location."
            ),
            action=(
                "Run this service from a supported region (US, Singapore, EU) "
                "or continue development using mocked TikTok Ads APIs."
            ),
            retry_allowed=False
        )

    if code == 401:
        return FailureDecision(
            explanation="Your OAuth access token is invalid or expired.",
            action="Re-authenticate using TikTok OAuth to obtain a new token.",
            retry_allowed=True
        )

    if code == 400:
        return FailureDecision(
            explanation=f"Request rejected: {message}",
            action="Correct the invalid field and retry submission.",
            retry_allowed=True
        )

    return FailureDecision(
        explanation="An unknown error occurred.",
        action="Check logs or contact TikTok Ads support.",
        retry_allowed=False
    )

