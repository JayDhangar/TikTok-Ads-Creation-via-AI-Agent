import json
from agent import AdValidator, api_failure
from tiktok import submit_ad, val_music_id
import os
from agent import ask_agent,PROMPT

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "state.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")

def load_state():
    with open(STATE_FILE) as f:
        return json.load(f)

def load_token():
    with open(TOKEN_FILE) as f:
        return json.load(f)

def collect_inputs(state):
    for field, instruction in Instructions.items():
        if not state.get(field):
            question = ask_agent(PROMPT, f"{instruction}\nReturn only the question to ask the user.")

            print("\nAgent:", question)
            answer = input("User: ").strip()

            state[field] = answer

            # Save progress after each step
            with open(STATE_FILE, "w") as f:
                json.dump(state, f, indent=2)

Instructions = {
    "campaign_name": "Ask the user for a campaign name (minimum 3 characters).",
    "objective": "Ask the user to choose an objective: Traffic or Conversions.",
    "ad_text": "Ask the user for ad text (maximum 100 characters).",
    "cta": "Ask the user for a Call To Action (CTA).",
    "music_option": (
    "Ask the user to choose a music option: "
    "existing, custom, or none. Explain the rules briefly.")}

def Orchestration_agent():
    """
    AdCreationOrchestrator:
    Coordinates conversation, validation, music logic,
    ad submission, and failure handling.
    """
    print("Starting TikTok Ads AI Agent\n")

    state = load_state()
    collect_inputs(state)

    token_data = load_token()
    access_token = token_data["access_token"]
    

    ok, error = AdValidator.validate_basic(state)
    if not ok:
        print("Validation Failed")
        print("Reason:", error)
        return
    
    if state["music_option"] == "existing":
        if not state.get("music_id"):
            print("Music ID required for existing music option")
            return

        ok, err = val_music_id(state["music_id"])
        if not ok:
            print("Music Validation Failed")
            print("Reason:", err["message"])
            print("Action: Provide a valid TikTok music ID or choose another option.")
            return

    elif state["music_option"] == "custom":
        print("Simulating custom music upload")
        state["music_id"] = "music_1"
        print("Custom music uploaded. Music ID:", state["music_id"])

    elif state["music_option"] == "none":
        ok, error = AdValidator.validate_music(state)
        if not ok:
            print("Music Rule Violation")
            print("Reason:", error)
            print("Action: Add music or change objective to Traffic.")
            return

    else:
        print("Invalid music option selected")
        return

    print("\nSubmitting ad to TikTok Ads API...\n")

    success, api_error = submit_ad(state, access_token)

    if not success:
        decision = api_failure(api_error)

        print("Ad Submission Failed")
        print("Explanation:", decision.explanation)
        print("Suggested Action:", decision.action)
        print("Retry Possible:", "Yes" if decision.retry_allowed else "No")
        return

    print("Ad submitted")

if __name__ == "__main__":
    Orchestration_agent()


