---
name: blazium-games-store-page
description: Create or update a Blazium Games store page. Drafts the name, tagline, and description from a pitch, creates the page as a draft, updates copy, fills in the taxonomy, images, and similar titles until the listing check passes, sets a price or donations, changes visibility, and runs an alpha or beta listing. Use when the user wants to create a game page, write store copy, rename a game, price a game, accept donations, publish a page, or take alpha or beta applications on Blazium Games.
license: MIT
---

# Blazium Games: Store Page

Create and edit the public page at `https://<username>.blazium.games/<vanity_name>`.

## Invoke This Skill When

- "Create a Blazium Games page for my game", "write my store description"
- "Make my game public", "change the tagline"
- "Sell my game for $4.99", "let players donate"
- The `bootstrap_game` prompt needs a page to exist

## Prerequisites

- The `blazium-games` MCP server is connected with write access
- Creating a page needs an account-level token (a project-bound token can only edit its own game) and developer mode on the account. `4105` means it's off. `get_account` shows `developer`. When the person delegated their account, accept the developer terms with `accept_agreement` (slug `developer-terms`, from `list_agreements`) and then call `enable_developer_mode`. Otherwise the human turns it on at https://blazium.games/settings and accepts the developer terms
- Going public, setting a price, and uploading need the owner's email verified. Check with `get_account`; if `email_verified` is false, call `request_email_code`, ask the human for the code from their inbox, then call `verify_email`. Updates that set `visibility` to `public` fail with code `4096` until then

## 1. Find or create

1. Call `list_games`. If a game matches the user's project, use its `uid` and go to step 3 (Update).
2. Otherwise draft copy. Use the `draft_game_page` prompt with a short `pitch`, or write:
   - `name`
   - `tagline`: one factual line. This is the share-card description on Discord, X, and Google. Do not put private contacts, keys, or unreleased URLs in it
   - `description`: markdown, two short paragraphs, facts only. Its first plain line is the share description when there is no tagline
3. Confirm the copy with the user.

If the game is already on Steam, the user can copy its store page instead at https://blazium.games/import/steam. That needs their Steamworks Web API key, so it is website-only: never ask for the key or accept it in chat. See https://docs.blazium.games/docs/steam-import. Achievements and integer stats can be pulled from Steam once Steam auth verification is on; push and two-way sync are not available, because Steam publishes those definitions only on the Steamworks site.

## 2. Create

Call `create_game`:

| Field | Notes |
|-------|-------|
| `name` | Required |
| `tagline` | One line |
| `description` | Markdown |
| `visibility` | Start with `draft`. Options: `draft` (owner and admins), `owner` (also owner and admins), `invisible` (link only), `public` |
| `asset_type` | `game`, `application`, `tool`, `mod`, `plugin`, `game_asset`, `dev_asset`, `rom`, `screensaver`, or `live_wallpaper` |
| `vanity_name` | URL slug, lowercase with dashes |
| `parent` | Required for `tool`, `mod`, and `plugin` before they can go public: `{"game": "uid-or-vanity"}` for a listing on Blazium Games, or `{"external_name": "...", "external_url": "https://..."}` for a game that isn't. Ask the user which game it's for |
| `adult` | `true` only if the user says it has sexual content or nudity. Adult pages are hidden from search, recommendations, and search engines, and need the player's opt-in |
| `status` | Optional listing stage at create time: `release`, `development`, `prototype` (the default), `alpha`, `beta`, `onhold`, `archived` or `cancelled`. Not the release channel |
| `indexable` | `false` keeps the page out of search engines and AI crawlers. Default `true`. A new page is indexable from the start, but it stays `draft` until the listing check passes and the owner makes it public |

Keep the returned `uid`.

## 3. Update

Call `update_game` with `uid` and any of `name`, `tagline`, `description`, `visibility`, `status`, `preview_auto_join`, `sell_alpha`, `sell_beta`, `alpha_price_cents`, `beta_price_cents`, `alpha_access_only`, `beta_access_only`, `alpha_for_buyers`, `beta_for_buyers`, `alpha_credit_paid`, `beta_credit_paid`, `alpha_applications`, `beta_applications`, `alpha_auto_join`, `beta_auto_join`, `asset_type`, `adult`, `indexable`, `parent`. An empty `parent` object clears it. To polish existing copy, run the `improve_game_copy` prompt with the current description first.

`status` is the listing stage: `release`, `development`, `prototype`, `alpha`, `beta`, `onhold`, `archived`, or `cancelled`. `alpha` and `beta` close play and download except for the owner, an accepted admin, someone who bought access, or someone with a preview seat. When the stage takes applications and is not sold, only accepted people get its builds, also if they already have the game. That stage is not the release channel. Each channel has the same controls: sell access (`sell_alpha` or `sell_beta`, with a price in cents when turning it on), allow people to apply, and join without approval. Sold access includes the full game. Set `alpha_access_only` or `beta_access_only` to `true` only when the user wants to sell the builds of that channel without the game: buyers then do not own it, and the store page says so before they pay. A change affects later purchases only and applies to all editions of that channel; to change one edition, use `upsert_sku` with `access_only`. A more expensive edition does not include alpha or beta access. Two more settings per channel are off by default; ask the user before turning one on. `alpha_for_buyers` or `beta_for_buyers` lets people who paid for the game in without applying (while access is sold, only those who paid at least its price); it does nothing while selling and applications are both off. `alpha_credit_paid` or `beta_credit_paid` lets people who paid for the game pay only the difference for the access, at least $0.50; a free copy always pays the full price. Applications are on for a new game. Selling off and applications off makes that channel invite only. Join without approval only applies while applications are on. Turning it on does not accept people who are already waiting. A seat in alpha does not unlock a sold beta, and the reverse. Do not use `set_channel` for the seat. `set_channel` follows exactly one of `stable`, `alpha`, or `beta`, and one call replaces the other.

`list_preview_applications` lists applicants (username, when they applied, preview seat or ownership; never an email) and returns `pending`, the number waiting. To hear about each new one, watch `application.created`. The owner and admins also get an email. `decide_preview_application` takes `action` `accept`, `decline`, `remove`, `grant`, or `invite`. Accept grants a preview seat. Decline and remove revoke it. `invite` with `username` writes an accepted application and a seat. `grant` gives that one person ownership and keeps their play time. `grant_preview_ownership` with `confirm: true` does that for every current holder. Pending, declined, and withdrawn applications stay as they are, and someone who already owns the game is skipped. Both grants wait for the account owner: approve with `approve_request` (`on_behalf_of_user` and `agent_assumes_responsibility`, both true), then retry with the same `idempotency_key`. Run the grant while the game is still alpha or beta. Leaving both stages drops preview seats and does not create ownership. A preview seat is not ownership. Guide: https://docs.blazium.games/docs/storefront/alpha-beta

For mods and plugins, set how to install them with `set_mod_settings` (`install_path` relative to the game folder, `loader` such as `bepinex`, markdown `instructions`). `game_min_version` and `game_max_version` say which versions of the parent game it was made for; ask the user, do not guess. For press coverage, fill the press kit with `set_press_kit`; it powers the page's `/press` page and `press.zip`, and `website_url`, `wiki_url` and `trailer_url` also show on the store page. If the game is also on Steam, GOG, Epic Games Store, itch.io or another store, read the current links with `get_store_links`, then pass the full list to `set_store_links` (one https link per store, on that store's own site); they show as "Also on". Players can suggest tags; list them with `hide_community_tag` without a `tag`, and hide one only when the user asks.

Before switching to `public`, confirm with the user and make sure the owner is verified. `invisible` keeps the page reachable by link but out of listings.

## 3b. Listing (required before public)

A page can't go public until the listing check passes (`4225` otherwise).

1. Call `game_setup_walkthrough` first and follow `next_tool`. It returns the failing checks, the limits, and does not change the page. Call `validate_listing`. It returns `errors`, `warnings`, and the allowed values.
2. Fix the taxonomy with `update_game_taxonomy`: at least 3 `tags`; for games and ROMs also `genres`, `session_bucket`, `players_min`/`players_max`, `net`, and `inputs`; for mods, plugins, and assets `engines`. A tagline and a description of at least 50 characters are errors. Only use values from the check's vocabulary (`4071` otherwise). Ask the user rather than guessing player counts, network mode, or content warnings. Ask whether to set `authorship` (`human`, `human_agent`, or `agent_heavy`) and an optional `authorship_credit`; never pick it for them. Ask which parts used generative AI and set `ai_uses` (`art`, `audio`, `code`, `text`, `voice`, `runtime`, or an empty list for none) and `ai_use_note` (up to 500 characters: what AI was used for and what it was not, in their words) from their answer. Tools, mods, and plugins also need a `parent`, and plugins an engine. A public page cannot be saved in a state that fails this check.
3. Images: PNG, JPEG, GIF, or WebP, sniffed from the file bytes. Wide images need width/height between 1.70 and 1.85. Recommended, and the accepted range: thumbnail 1280x720 (960x540 to 1920x1080, 5 MB), cover 1024x576 (1024x576 to 2048x1152, 8 MB), screenshot 1920x1080 (1280x720 to 2048x1152, 10 MB). A public page needs a cover, a thumbnail, and 4 to 20 screenshots. Add at most 10 at a time. A game can change images 60 times an hour. The account avatar is uploaded on the settings page, not here. MCP never uploads images. Give the user the `chauffeur media` commands (`set_media` returns them), for example `chauffeur media cover art/cover.png` and `chauffeur media add shots/*.png` (add `--fit` to scale an image down when it is over the size limit), run with the game's deploy key, or point them to the game's edit page on the website. See https://docs.blazium.games/docs/cli/media
4. A clean build: ship one with `blazium-games-deploy`, then check `scan_status` until a file is `clean`. If a file is `infected` or `error`, tell the user; it was removed and must be rebuilt and uploaded again. A `screensaver` or `live_wallpaper` can be flagged as a false positive, because unsigned Windows programs often match malware signatures. When the rejected file's scan entry names a signature and `file_sha256`, and the user says the build is safe, tell them staff can approve that exact file by its SHA256 and that a changed file is scanned again. Do not promise approval, and do not rebuild only to get past the scanner.
5. Optionally `set_similar_games` with up to 10 public titles the user names.
6. Call `validate_listing` again; when `ready` is true, set `visibility` to `public`. To release at a set date and time instead, ask for the date, time and time zone and call `schedule_release` with `release_at` (for example `2027-01-15T12:00:00-05:00`). An empty `release_at` cancels it. Make sure the version players should get is on stable first.

## 4. Price or donations (optional)

Call `set_game_price` with `uid` and:

| Field | Notes |
|-------|-------|
| `price_cents` | `0` for free, or `99` to `50000` ($0.99 to $500) |
| `donations_enabled` | Free games only. Donations are $1 to $500 |

To sell several editions (standard, deluxe, beta access, or a bundle with the user's other listings), use `upsert_sku` instead; up to 8 per listing. An `alpha_access` or `beta_access` edition includes the full game unless `access_only` is `true`. Left out when you replace one, it stays as it is. The listing price then follows the cheapest edition with the full game and `set_game_price` returns `4164`.

Tell the user what they will receive before setting it: each sale or donation pays the full price (a $10 game pays $10.00), and the buyer pays a service fee of 8% + $0.25 on top ($11.05 before tax and card processing). Earnings unlock 7 days after each sale, when the refund window closes, and can be cashed out then. Playtime does not release them sooner. Cash-out (8% + $0.25 on Free, 7% + $0.25 on Grow, or 6% + $0.25 on Scale, from the best plan the account owns; the $0.25 is charged once per cash-out, not per sale; $25 minimum; direct Solana USDC also deducts estimated network fees) is on the Earnings page (`/dashboard/earnings`) or through `cash_out`. Stripe USD payouts are processed on weekdays from 8:00am to 5:00pm Pacific, PayPal can take up to 14 business days, and Solana payouts (`solana`, off by default; any payout change holds cash-outs for 48 business hours) up to **45 business days**. Any ready rail (`get_payout_methods`, `set_paypal_payouts`, `set_solana_payouts`) counts so a listing can charge. Paid games can only be downloaded by buyers. Sales are listed by `list_game_sales`.

Details: https://docs.blazium.games/docs/payments/selling

## 5. Verify

Call `get_game` and give the user the page URL (`page_url` from `get_deploy_info`, or `https://<owner>.blazium.games/<vanity_name>`).

After launch, read reviews with `list_reviews` and answer with `reply_to_review`; hosts that support MCP Apps show them in the reviews view, with a reply box on each card. To hear about each new review, subscribe to `review.created` for the game (`events/poll`, `events/stream`, a webhook, or the `watch_game_events` prompt). The event carries the `review_uid`, whether the player enjoyed it, and play time, never the review text.

Videos and changelogs are managed on the website or through builds (`blazium-games-deploy`). Image sizes: https://docs.blazium.games/docs/graphical_assets_guidelines

## Docs

- https://docs.blazium.games/docs/listings
- https://docs.blazium.games/docs/content-rules
- https://docs.blazium.games/docs/press-kit
- https://docs.blazium.games/docs/steam-import
- https://docs.blazium.games/docs/seo-and-indexing
- https://docs.blazium.games/docs/developer-mode
- https://docs.blazium.games/docs/mcp/reference
