
"""this part is used if we have got token from tiktok OAuth"""
# class OAuthError(Exception):
#     pass

# def get_access_token():
#     try:
#         # simulate token fetch
#         return "mock_access_token"
#     except Exception:
#         raise OAuthError("OAuth failed")

def val_music_id(music_id:str):
    """
    Simulates TikTok Ads API music validation.

    Rules:
    - Music IDs starting with 'valid' are accepted
    - All others are rejected
    """
    if not music_id:
        return False, {
        "code": 400,
        "message": "Invalid or unauthorized music ID"}
    
    if music_id.startswith("valid"):
        return True, None
    
    return False, {
        "code": 400,
        "message": "Invalid or unauthorized music ID"
    }

def submit_ad(payload:dict, access_token:str):
    """
    Simulates TikTok Ads ad submission.

    Behavior:
    - Always fails with geo-restriction (403)
    - This is intentional for demonstrating failure reasoning
    """
    return False, {
        "code": 403,
        "message": "Access denied due to geo-restriction"
    }
