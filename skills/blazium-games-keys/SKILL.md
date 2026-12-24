---
name: blazium-games-keys
description: Inspect and rotate Blazium Games credentials, including MCP API keys and per-game deploy keys, with warnings before destructive rotation and the owner's approval, and create redeemable game keys and gift links. Use when the user wants to rotate, revoke, list, or replace a Blazium Games key, suspects a key leaked, or wants to hand out game keys.
license: MIT
---

# Blazium Games: Keys

Blazium Games has two kinds of credentials:

| Credential | Used by | Rotate with | List with |
|------------|---------|-------------|-----------|
| MCP API key (`bgames_mcp_...`) | MCP clients without OAuth | `request_mcp_key` | `list_mcp_keys` |
| Deploy key (access token and secret) | chauffeur CLI and CI uploads (builds, symbols, store images) and downloads (crash dumps, logs and stack traces, symbols, build files, store images); it reads only that game's data and changes no ticket or crash | `request_deploy_key` | `get_deploy_info` (`keys[]`, short code only). The access token stays on the Deploy keys tab |

## Invoke This Skill When

- "Rotate my Blazium Games key", "my deploy key leaked", "list my keys"
- A CI upload fails with an authentication error after someone rotated keys

## Prerequisites

- The `blazium-games` MCP server is connected with write access
- MCP key tools need an account-level token

## 1. Inspect

- MCP keys: call `list_mcp_keys`. Only prefixes are returned.
- Deploy keys: call `get_deploy_info` with the game `uid` and read `keys[]` (`uid`, `prefix`, `created_at`). get_deploy_info lists the short code only. It does not include the access token or the secret. The short code is the start of the access token and is not enough to upload. The access token stays on the Deploy keys tab.

## 2. Warn

Rotation is immediate and destructive:

- `request_mcp_key` invalidates **every** previous MCP API key on the account. Any client using an old key stops working. OAuth connections are not affected.
- `request_deploy_key` replaces the previous key and returns both values once, after the project owner approves. The owner has 6 hours to approve, and the retry has to follow within 6 hours of that. The access token can be copied later from the Deploy keys tab. The secret cannot. Creating a new deploy key replaces the previous one. Uploads that used the old key stop working, and so does `chauffeur events tail` running with it. A deploy key has no expiry date. It works until it is replaced or deleted, or the admin who created it leaves the project.
- Event webhooks (`events/subscribe`) made with an old MCP key end at their next delivery; the receiver gets a `terminated` notice. Subscribe again with the new key.

Ask the user to confirm and to name where the new access token and secret will be stored.

## 3. Rotate

Call the matching tool with an `idempotency_key` you make up (for example `rotate-deploy-<uid>-<date>`). Over MCP the first call returns HTTP 202 with `approval_required: true` (code `4214`), `email_sent`, and an `approval` object. Pass `approval.uid` as `approval_id`, and give the human `approval.confirm_url`; the account owner also gets an email with the link and a 6-digit code. If the human asked you to do this, approve it yourself with `approve_request` (`on_behalf_of_user` and `agent_assumes_responsibility`, both true); otherwise ask the human to approve, then either call `confirm_approval` with the code they read to you or poll `get_approval` until `approved`. A project-bound token can't call either (`4030`), so wait for the human to say they approved from the email. Call the rotation tool again with the same `idempotency_key`. Each approval works once. If the human denies it you get `4215`; stop.

When you act for the account owner (`on_behalf_of_user` and `agent_assumes_responsibility`, both true), you can approve the rotation in band instead of waiting for the emailed link. Call `approve_request` with `approval_id` set to the response's `approval_uid`, then retry the rotation with the same `idempotency_key`. The response's `expires_in_seconds` shows how long the approval lasts. Approve only the rotation the person asked for.

The secret is returned once. Tell the user to store it in a CI secret store, a password manager, their shell environment, or a gitignored `.env` file, then stop repeating it. Never write it to a temp file, a log, or a committed file.

## 4. Update consumers

- MCP key: a pasted client config may contain `Authorization: Bearer`. The agent does not set that header. It calls `elevate_session` with the new key.
- Deploy key: update `BLAZIUM_ACCESS_TOKEN` and `BLAZIUM_SECRET_KEY` in every CI system, for example with `gh secret set BLAZIUM_ACCESS_TOKEN`.

## Revoking OAuth access

OAuth grants and project-bound MCP keys are managed at https://blazium.games/settings/mcp and in each game's settings. Revoking there does not require rotating API keys.

## Project keys and admins

- Each owner and admin creates their own project key. Creating one replaces only your own previous key for that project.
- Adding an admin over MCP waits for the owner's approval, and deleting a deploy key does too. Only the owner can add admins or remove other admins (`4034`).
- Removing an admin revokes their key for the project.
- The owner can turn off MCP access for admins on the project's MCP tab (website only). That revokes admins' keys and blocks their account keys and OAuth for that project.

## Game keys (redeemable codes)

Redeemable game keys are not credentials; they give players a copy of the game. They need a token with `mcp:money` (or full access).

1. `create_key_pool` with the game `uid` and a `name`.
2. `grant_keys` with `pool`, `n` (1 to 5000), and an `idempotency_key`. The codes come back once, as a `csv_url` that downloads one time within an hour. More than 100 at once returns `approval_required` like a rotation.
3. `create_gift_link` makes a single-use redeem link for one person, shown once.
4. `list_key_pools` shows size, redeemed, unredeemed, and gift link counts. Codes can't be shown again.

Redeeming a key is not a sale, so it sends no `sale.completed` event. Paid purchases do; watch `sale.completed` and `refund.created` on the events feed (`mcp:money`) to follow them (see `blazium-games-purchases`).

## Read-only tokens

If the user approved the connection with **Read-only access**, the token only has `mcp:read`. Rotation tools then fail with HTTP 403, code 4031 ("This token is read-only"). Ask the user to reconnect without the read-only option, or to rotate on the website. A token from a narrower preset without `mcp:keys.manage` gets `4073`; reconnect with the **Keys** or **Full access** preset.

## Docs

- https://docs.blazium.games/docs/mcp/access-and-keys
- Permissions, scopes, and error codes: https://docs.blazium.games/docs/legal/permissions
