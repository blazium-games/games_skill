---
name: blazium-games-payments-402
description: Pay over HTTP 402 using Machine Payments Protocol (MPP) and x402 V2, manage Solana Payment Channels (session/upto), configure Direct Solana USDC developer payouts (45-business-day SLA), and meter Scripted API endpoints. Use when setting up agentic payments, chauffeur pay/channels/solana/payouts, or HTTP 402 checkout flows on Blazium Games.
license: MIT
---

# Blazium Games: HTTP 402, Payment Channels, and Crypto Payouts

Blazium Games supports HTTP `402 Payment Required` on wallet top-ups, direct store checkouts, and metered Scripted API routes via **MPP** (`Authorization: Payment`) and **x402 V2** (`PAYMENT-SIGNATURE`), plus off-chain **Solana Payment Channels** (`session` / `upto`).

## 1. Protocols & Payment Channels

| Protocol | Challenge header | Credential header | Supported rails |
| --- | --- | --- | --- |
| **MPP** | `WWW-Authenticate: Payment` | `Authorization: Payment <base64url>` | Solana USDC, Stripe SPT |
| **x402 V2** | `PAYMENT-REQUIRED` | `PAYMENT-SIGNATURE` | Solana USDC, Base USDC |

- **Wallet top-up (`$5`–`$500`, +1.5% fee):** use `create_mpp_top_up` + `pay_with_mpp`, or `create_x402_top_up` + `pay_with_x402` on `blazium-games-player`, or `chauffeur wallet top-up --amount-cents ... --method mpp --pay`.
- **Solana transfers need the `reference` of the request.** Put it into the transfer as a read-only account. Never send USDC to the address without it. `amount_cents` is the balance to add, the same number in both calls, not the total with the fee.
- **If a transfer that was already sent is refused, do not send it again.** Give the human the transaction signature for support@blazium.games.
- **Direct HTTP 402 checkout:** `purchase_game`, `donate_to_game`, and `buy_post` accept `method: "mpp" | "x402"`. `pledge` is wallet or card. Or use `chauffeur pay <url> --max-cents ...` (with `--dry-run` to quote first).
- **Solana Payment Channels:** opening is not available at the moment (`5033`); do not offer it. Opening needs `payer_signature`, made with the payer wallet over `blazium:channel-open:v1:<account uid>:<open_tx_sig>`. Sign it only if it names the human's own account and deposit. When channels are on: open once (`open_payment_channel` or `chauffeur channels open --deposit-cents ... --scope sapi --game-uid <uid> --tx <sig>`), issue monotonic 50-byte Ed25519 vouchers (`submit_channel_voucher` / `chauffeur channels voucher`), and settle/refund unspent USDC (`close_payment_channel` / `chauffeur channels close`).

## 2. Metered Scripted API Endpoints (`games_sapi`)

Add an optional `payment` table to any top-level Luau route:

```lua
payment = {
    price_cents = 5,   -- 1 to 50000 cents
    mode = "402",      -- "402" or "channel"
}
```

When set, `games_sapi` returns HTTP `402` with MPP + x402 V2 challenges until verified and injects `x-payment-verified`, `x-payment-price-cents`, `x-payment-protocol`, `x-payment-channel` (payment channels only), `x-payment-method`, and `x-payment-ref` (all other payments) into `req.headers`.

## 3. Developer Crypto Payout Rails (45 Business Days)

On the developer server (`blazium-games` with `mcp:write` or `mcp:money`) or via `chauffeur payouts`:

| Rail | Setup | Arrival SLA | Notes |
| --- | --- | --- | --- |
| **Stripe USD** (`stripe`) | Stripe Express onboarding | Weekdays 8am–5pm Pacific | US bank transfers |
| **Direct Solana** (`solana`) | `set_solana_payouts` (address) | Up to **45 business days** | Direct SPL USDC; deducts Solana gas/ATA fee; 48-business-hour payout hold on any change |
| **PayPal** (`paypal`) | `set_paypal_payouts` (email) | Up to **14 business days** | Manual staff dispatch |

Stripe Crypto (`set_stripe_crypto_payouts`) is not available at the moment and answers `5032`. Do not offer it.

Every cash-out (`cash_out` / `chauffeur payouts cash-out`) waits 64 business hours before dispatch and always requires account owner approval.

## Docs

- https://docs.blazium.games/docs/payments/mpp-and-x402
- https://docs.blazium.games/docs/payments/wallet-and-cash-out
- https://docs.blazium.games/docs/cli/payments
