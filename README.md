A TikTok Developer app was created and client credentials were obtained.
Due to TikTok Ads regional restrictions and PKCE requirements, live Ads API access is not available.

Token:
Due to TikTok Ads OAuth restrictions (PKCE + regional limitations),
a mocked OAuth access token is stored in `token.json`. This token
is used to simulate authenticated requests and demonstrate error handling.

State:
Conversation progress and ad configuration inputs are stored in
`state.json` to ensure deterministic, resumable agent behavior.

OAuth & Token Handling
TikTok Ads uses OAuth (not API keys).
Because live OAuth authorization cannot complete, a mocked OAuth access token is stored in token.json.
This token is used to simulate authenticated API requests and to demonstrate proper error handling and retry decisions.

