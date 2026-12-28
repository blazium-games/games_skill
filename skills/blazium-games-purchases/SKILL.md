---
name: blazium-games-purchases
description: Buy games and donate on Blazium Games from the account's stored balance. Quotes the price and tax, confirms with the human, buys with an idempotency key, handles per-agent spending limits and emailed approvals, low balance, tops up by card link or x402 USDC, and fetches download links. Use when the user wants to buy, purchase, donate to, or download a game on Blazium Games, check their balance or library, or add balance.
license: MIT
---

# Blazium Games: Purchases

Agents buy only from the stored balance and only after telling the human the exact total. Within the limit the human set for this agent a purchase completes at once; anything else waits for the human to approve it by emailed link or code.

## Invoke This Skill When

- "Buy <game> on Blazium Games", "donate $5 to <game>"
- "What's my Blazium Games balance?", "add $20 to my balance"
- "Download <game>", "what games do I own?"

## Prerequisites

- The `blazium-games-player` MCP server (`https://mcp.blazium.games/player`) is connected with `player:buy` (the human ticked **Allow purchases**). See `blazium-games-player`. Buying is only on that server; a developer token gets `4034`
- The account email is verified
- Optional: the human set a spending mode for this agent at https://blazium.games/settings/mcp (unlimited, monthly, yearly, or one-time limit). Without one, every purchase needs their approval

## 1. Check the account

1. Call `get_account`. If `email_verified` is false, call `request_email_code`, ask the human for the code from their inbox, and call `verify_email`.
2. Call `get_agent_policy`. `limit_mode` is `unset` (every purchase needs approval), `unlimited`, `monthly`, `yearly`, or `one_time`; `limit_cents` minus `spent_in_period_cents` is what you can spend without approval. Only the human changes it, at https://blazium.games/settings/mcp.
3. Call `get_library` to see whether the game is already owned. If it is, skip to step 5 (Download), unless they want alpha or beta access that their copy does not include. A preview seat from an alpha or beta is not ownership, so `quote_purchase` and `purchase_game` still run. A seat is enough to download: go to step 5 when they only want to play. `access_channels` names the channels they bought. An entry with `access_only: true` is alpha or beta access they bought without the full game: they do not own the game and can still buy it at its full price.

## 2. Quote

Call `quote_purchase` with the game `uid` (or vanity name). For a donation to a free game, pass `kind: "donation"` and `amount_cents` (100 to 50000).

If `get_game_details` lists `skus` (editions such as deluxe, beta access, or a bundle), ask the human which one and pass its slug as `sku` to both `quote_purchase` and `purchase_game`. Without `sku` the cheapest edition with the full game is bought, never access without it. Owners of a cheaper edition pay only the difference. Alpha or beta access is not part of a more expensive edition. Someone who owns the game without it buys it at the quoted price, which is the full price unless the developer subtracts what they paid (never for a free copy), or they apply with `apply_preview` when `can_apply` in the `access` of `get_game_details` is `true`. The access is added to their copy: they keep the edition they have, and a refund takes back only the access.

An edition with `access_only: true` opens only the alpha or beta builds. The full game is not included. The quote then has `access_only: true` and a `note` with the words to pass on. Without that field, alpha and beta access include the full game. A free game can sell such access too: its price stays 0, so always pass the `sku`, and use the words in `note`, which say that the full game is free. For someone who owns the game, `note` says that they keep it.

The quote returns price, `service_fee_cents` (8% + $0.25), tax, and `total_cents`. Tax depends on the human's saved address.

## 3. Confirm with the human

Show the game, price, tax, and total in dollars, and say it will come from their Blazium Games balance. When the quote says `access_only: true`, also say: "You are buying alpha access only. The full game is not included." (or beta, or the words in `note` for a free game or an owner). Say it before they answer, for every payment method. Wait for an explicit yes. Never buy on an assumed or earlier approval.

## 4. Buy

Call `purchase_game` (or `donate_to_game` with the same `amount_cents`) with:

| Field | Value |
|-------|-------|
| `uid` | The game |
| `sku` | Optional edition slug, the same one you quoted |
| `access_only` | The value from the quote. Always pass it when the quote has it |
| `confirm_total_cents` | `total_cents` the human approved |
| `idempotency_key` | A new unique string, for example a UUID. Reuse it only to retry this same purchase after a network error |

| Code | What to do |
|------|------------|
| `4094` | The total changed. Show the new total from the error and ask again, then retry with a new idempotency key |
| `4277` | The edition changed: it now includes the full game, or no longer does. Nothing was paid. Tell the human what the message says, quote again and wait for a new yes. Never retry with the new value on your own |
| `4020` | Not enough balance. Go to step 6 (Add balance) |
| `4221` | No billing address for tax. The human must top up by card once (`create_top_up_link`) or buy on the website |
| `4214` | Not an error: `approval_required`. Go to step 4b (Approval) |
| `4215` | The human denied it. Do not retry |
| `4095` | That idempotency key was used for a different purchase. Use a new key |
| `4212` | This token can't buy: no `player:buy`, or a project token. The human reconnects the player server with **Allow purchases** |
| `4096` | Email not verified. Go back to step 1 (Check the account) |
| `4090` | The human already owns the game. Skip to step 5 (Download) |
| `4091` | It's the human's own game; they can't buy it |
| `4092` | The game is free; no purchase needed. Skip to step 5 (Download). To buy its alpha or beta access, pass that edition's `sku` |
| `4093` | The game doesn't accept donations |
| `4155` | Unknown edition. Check `skus` in `get_game_details` |
| `4157` | The human already owns this edition or a higher one. A higher one does not include alpha or beta access |
| `4165` | Alpha or beta access is sold as an edition. The message names Alpha or Beta. Offer that `alpha_access` or `beta_access` edition from `data.skus`. One edition does not include the other channel |
| `4030` | A project-bound developer token. Use the player server instead |
| `4034` | Buying moved to the player server; the developer copies no longer work. Use `blazium-games-player` |

## 4b. Approval

The result has `approval_required: true` and an `approval` with its `uid`. The human got an email with a link and a 6-digit code.

1. Tell the human: approve with the link in the email, or read you the code. A client with URL elicitation opens the approval page for them instead.
2. If they asked you to buy it, you may approve it yourself with `approve_request` (`on_behalf_of_user` and `agent_assumes_responsibility`, both true), then retry. Otherwise, if they give you the code, call `confirm_approval` with `approval_id` and `code`. `4216` means the code is wrong or expired.
3. Otherwise call `get_approval` after they say they approved, or wait for the `approval.decided` event when events are on. `status` is `pending`, `approved`, `denied`, `expired`, or `used`.
4. Once `approved`, call `purchase_game` (or `donate_to_game`) again with the same `idempotency_key` and `confirm_total_cents`. The approval covers only that purchase and expires after 30 minutes; if it expired, the retry sends a new email.

## 5. Download

1. Call `install_build` with the game's `uid` and the human's `os` and `arch`. It picks from the files this account may download, so it also works for a game that has only alpha or beta builds. Do not pick a file from the public game page: that page leaves those builds out. Without `channel` it takes the channel the human follows, then stable, then another one they can download from. Tell them the `channel` in the answer when it is not stable.
2. Give the human the `handoff` link, which opens the install in BlaziumLauncher, or the `download_url` with its `checksum`. The URL lasts 5 minutes; give it to them right away.
3. When the URL has expired, call `get_download_link` with `file_id` set to the `file_uid` from step 1.

Preview seats, and free games that are not in alpha or beta, work the same way without buying. If the answer says the scan is `scanning` or `pending`, or the error is `4099`, try again later. If it says `infected`, waiting does not help: tell them, and do not offer another way to download it.

## 6. Add balance

Call `get_wallet` and `get_payment_options`, then either:

- **Card:** `create_top_up_link` with `amount_cents` (500 to 50000). Give the URL to the human; you cannot pay by card. Check `get_wallet` after they say it is done.
- **USDC over MPP or x402 V2:** only if you have your own wallet and the human agreed. Over MPP, call `create_mpp_top_up` (`amount_cents`, `idempotency_key`), settle or sign the returned `Payment` challenge (a Solana transfer needs its `reference`), then call `pay_with_mpp` (`amount_cents`, `authorization` or `payment_signature`, `idempotency_key`). Over x402 V2, call `create_x402_top_up` (`amount_cents`, optional `network`), sign a payment for the returned requirements, then call `pay_with_x402` (`top_up_id`, `payment_payload`). You can also pass `method: "mpp" | "x402"` to `purchase_game` or `donate_to_game` for direct HTTP 402 purchases, or manage Solana Payment Channels that are open (`submit_channel_voucher`, `close_payment_channel`). New channels can't be opened at the moment. Credit appears after settlement. If a transfer that was already sent is refused, do not send it again: support@blazium.games needs the transaction signature.

Top-ups add a processing fee (shown by `get_payment_options`). Credit from a top-up can be spent. A player balance cannot be cashed out.

## Rules to tell the human when relevant

- A refund is a human action: the buyer chooses Request a refund in the Library on the website, within 7 days and before 2 hours of play after the purchase, and is credited to the account balance, never to a card. An agent cannot ask for a refund or check one (`4084`) unless Blazium staff turned on MCP refunds for that account, and then the owner approves each request. Donations are not refundable.
- After a purchase pays, the player server sends `purchase.completed` when events are on, so an agent waiting on a card checkout can watch that instead of calling `get_library` again. A developer following their own game's sales watches `sale.completed` and `refund.created` on the developer server (`mcp:money`); those carry ids and amounts, never payment details.
- Payouts and earnings belong to a developer account and are on the developer server only. The player server has no payout or cash-out tools; a player sees a balance (credit, top-ups, spendable).

## Docs

- https://docs.blazium.games/docs/payments/agent-purchases
- https://docs.blazium.games/docs/payments/top-up
