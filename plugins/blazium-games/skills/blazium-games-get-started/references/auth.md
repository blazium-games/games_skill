# Authentication

Connect to `https://mcp.blazium.games/developer` or `/player`. `/mcp` still reaches the developer server. No token is required to connect. A pasted client config may contain `Authorization: Bearer`. The agent does not set that header. It calls `elevate_session`. Do not call the server with Python.

## Sign up and sign in with no bearer

Call `initialize` with no token. `tools/list`, `prompts/list`, and `prompts/get` also need no bearer. Other calls still need a token.

- New person: follow `setup_account`. Call `create_account`, then `confirm_account` with the email code.
- Existing person: follow `sign_in`. Call `login`. When the answer is `otp_required`, call `confirm_account` with the email code. When it is `totp_required`, the account has an authenticator: its 6-digit code or a recovery code goes to `login`, never to `confirm_account`.

Send `accept_legal` and, on the developer server, `accept_developer_terms` only when the human agrees or asked you to handle their account, and send `on_behalf_of_user` and `agent_assumes_responsibility`, both true, with them. Without both flags the acceptance does not count (error `4115`). The developer server turns developer mode on. The player server leaves the account a player. An existing address gets the same answer and is not revealed. `create_account` shows Continue or Generate only when the call has no password. Generate makes a 20-character password that is never shown or returned. `login` never offers Generate. A password already on either call skips the form. When timezone is omitted, the person gets Enter a timezone or Use this machine. Use this machine is the only time the agent may send the machine's IANA zone. `confirm_account` returns that server's first key once (`bgames_mcp_` or `bgames_play_`) and does not return the website session. The connection becomes logged in only after sign-in succeeds. A later connection calls `elevate_session`. Do not set Authorization. A later confirm does not rotate a key that already exists. Setting up, replacing or turning off an authenticator stays on the website. Website signup at https://blazium.games/signup still works.

### Codes

- Emailed code (`otp_required`): `confirm_account`.
- Authenticator or recovery code (`totp_required`): `login`, as `code`. If the client cannot show a form, ask for the code last, then call `login` once more with the same `email`, `password` and that `code`. Never send it to `confirm_account`.
- Still stuck: use OAuth, or have the person put a key from https://blazium.games/settings/mcp in the client settings.
- `401` `invalid_token`: the token expired or was revoked, so sign in again. `-32051`: the sign-in could not be checked and was kept. Try again in 30 seconds.

## Agents acting for the person

After sign-in, `get_account` can show `legal_acceptance_required`, `setup_required` or `authenticator: not_chosen`, with `next_gate`, `agent_can_clear` and `human_only`. When the human asked you to handle their account, call `continue_account_setup`. It accepts owed agreements, finishes setup, and (only when the human asked) skips the authenticator choice and turns on developer mode. It stops at the first step that needs the human and returns a link. To do one step, call `list_agreements`, then `accept_agreement` with each `slug`, `version` and `sha256`, or `finish_account_setup`, or `enable_developer_mode` (developer server only).

- Every one of these calls sends `on_behalf_of_user` and `agent_assumes_responsibility`, both true. Without both the call is refused (`4115`). Send them only when the human asked you to act for them.
- The human decides whether an agent may do this. They allow `accept_agreement` and `complete_account_steps` once under MCP settings (Choices) or with a box on the OAuth consent page, or the account was created through the agent, so its first key keeps the delegation. An agent cannot grant it to itself.
- Without that allow the call returns `approval_required` and emails the human a link and code. After they approve, retry with the same `idempotency_key`.
- A changed text is refused with the current one, so you only accept what `list_agreements` showed. Call it again and retry.
- The human is emailed each time an agent accepts or finishes a step, and can revoke the allow at any time.
- Never done by an agent: enrolling, replacing or turning off an authenticator, security codes, payouts and payment details, the spending limit, turning developer mode off, and linking GitHub, Discord, X or Steam. Send the human to `open_account_finish` (https://blazium.games/account/finish).

## OAuth (recommended)

- Discovery: `https://mcp.blazium.games/.well-known/oauth-protected-resource/mcp` and `/.well-known/oauth-authorization-server` (player server: the same paths ending in `/player`)
- PKCE `S256` (verifier 43-128 characters), dynamic client registration, and client ID metadata documents are supported
- Scopes: `mcp:read`, `mcp:write`, and the narrower `mcp:catalog.write`, `mcp:build.write`, `mcp:crash.read`, `mcp:crash.write`, `mcp:analytics.read`, `mcp:analytics.write`, `mcp:bugs.read`, `mcp:bugs.write`, `mcp:steam.manage`, `mcp:keys.manage`, `mcp:money`, `mcp:anticheat`
- Access tokens last 1 hour. Refresh tokens rotate on every use, so the client renews silently, but the sign-in still ends 30 days after it started
- Each refresh token works once. Reusing a spent one revokes the whole sign-in; the user then reconnects
- Details: https://docs.blazium.games/docs/mcp/oauth

On the consent page the user picks:

| Choice | Effect |
|--------|--------|
| Account | All games the user owns or admins, plus account tools |
| Single project | Only that game. Account tools (`get_profile`, `get_setup`, `list_mcp_keys`, `request_mcp_key`, `create_game`, `get_account`, approvals, payments, `blazium-games://me`) and other games return `403` code `4030` |
| Preset | **Store page**, **CI**, **Crash triage** (`mcp:crash.read mcp:analytics.read`), **Bugs** (`mcp:bugs.read mcp:bugs.write`), **Steam** (`mcp:steam.manage`), **Keys**, **Money**, **Anticheat**, **Read-only**, or **Full access**. A tool outside the preset returns `4073`. **Full access** does not include anticheat. **Anticheat** grants only `mcp:anticheat` |
| Read-only access | Only `mcp:read` is granted. Any write returns `403` code `4031` "This token is read-only" |

Revoke grants at https://blazium.games/settings/mcp.

## API keys

For headless agents and CI:

1. Create a key at https://blazium.games/settings/mcp, or call `request_mcp_key` from an existing account session.
2. Configure the client:

```json
{
  "mcpServers": {
    "blazium-games": {
      "type": "http",
      "url": "https://mcp.blazium.games/developer",
      "headers": { "Authorization": "Bearer bgames_mcp_YOUR_KEY" }
    }
  }
}
```

Keys start with `bgames_mcp_`. Issuing a new account key invalidates every previous account key. The owner and each admin can also create their own project key bound to one game from that game's MCP tab. Player keys start with `bgames_play_` and only work on `https://mcp.blazium.games/player`.

## Rules for agents

- Never print a full key or secret after the user has stored it. Refer to prefixes only.
- Never commit keys. Store them in CI secrets or a local `.env` that is gitignored.
- Rotating is destructive: warn before calling `request_mcp_key` or `request_deploy_key`.

## Server card

`https://mcp.blazium.games/developer/server-card` is the server card (name, version, endpoint, protocol versions, extensions, and authorization). The legacy `https://mcp.blazium.games/.well-known/mcp/server-card.json` is still served and still lists every tool, prompt, and resource. Read the server card above instead. `tools/list`, `prompts/list`, and `resources/list` are the live catalog.
