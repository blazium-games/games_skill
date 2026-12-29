# Blazium Games MCP tools

All tools call the Blazium Games API on behalf of the connected user. `uid` accepts a game uid or its vanity name. Tools marked **account** need an account-level token (a project token gets `4030`); tools marked **write** need `mcp:write` or the narrower write scope for that tool's group. Buying, wallet, and library are only on the player server at `https://mcp.blazium.games/player`. A developer token that purchases or tops up gets `4034`.

A preview does not save changes. If a removal needs confirmation, show the caller the exact item and scope first. Only set `confirm` after the caller agrees. A reply with `approval_required` means the change is still pending. Wait for the designated owner and retry the same request. Report success only when the service confirms the change.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_profile` | none | account | Authenticated user profile |
| `get_setup` | none | account | Account, games, public URLs, and key prefixes. No secrets |
| `list_games` | none | | Games the user owns or admins, plus pending admin invites |
| `get_game` | `uid` | | One game's settings and store page fields |
| `get_lobby` | `uid` | | Lobby settings and published packs: enabled, relay or scripted, TURN, the active checksum, and pack history |
| `set_lobby` | `uid` (required), `enabled`, `lobby_type` (`relay` or `scripted`), `ice_enabled` | write | Only the fields you pass change |
| `create_game` | `name` and `idempotency_key` (required), `tagline`, `description`, `visibility`, `status`, `asset_type`, `vanity_name`, `adult`, `indexable`, `parent` | account, write | Create a store page. A new page is `draft`, indexable unless `indexable` is `false`, and `status` defaults to `prototype`. Tools, mods and plugins need a `parent` before they can go public. Needs developer mode on the account (`4105`). The response includes `next_step`, which points to `game_setup_walkthrough` |
| `update_game` | `uid` (required), `name`, `tagline`, `description`, `visibility`, `status`, `preview_auto_join`, `sell_alpha`, `sell_beta`, `alpha_price_cents`, `beta_price_cents`, `alpha_access_only`, `beta_access_only`, `alpha_for_buyers`, `beta_for_buyers`, `alpha_credit_paid`, `beta_credit_paid`, `alpha_applications`, `beta_applications`, `alpha_auto_join`, `beta_auto_join`, `asset_type`, `adult`, `indexable`, `parent` | write | Update a store page; only passed fields change. An empty `parent` object clears it. `status` `alpha` or `beta` is the listing stage, not a release channel. Each channel has sell access, allow applications, and join without approval. `alpha_access_only` or `beta_access_only` `true` sells that access without the full game. `alpha_for_buyers` or `beta_for_buyers` lets people who paid for the game in without applying. `alpha_credit_paid` or `beta_credit_paid` subtracts what they paid from the price of the access |
| `list_preview_applications` | `uid`, optional `before` | | Applicants for an alpha or beta, newest first. Username and seat, never an email. `pending` counts everyone waiting. `next_before` is the next page |
| `decide_preview_application` | `uid`, `user_uid`, `username` (invite), `action` (`accept`, `decline`, `remove`, `grant`, or `invite`), optional `idempotency_key` | write | Accept grants a preview seat. Decline and remove revoke it. `invite` grants a seat by username. `grant` gives that person ownership and waits for the account owner. A seat does not unlock the other sold channel |
| `grant_preview_ownership` | `uid`, `confirm` (must be true), optional `idempotency_key` | write | Give ownership to every current preview holder. Skips people who already own it. Waits for the account owner |
| `get_game_analytics` | `uid`, optional `build` | | Store page views, visitors, downloads, browser plays, purchases, sign-ins, registered events, stable build health, Scripted API and lobby use. The periods are fixed (30 days, or the plan's history) and days are UTC. `build` limits only the registered events |
| `query_analytics` | `uid`, `metrics`, optional `more_games`, `from`, `to`, `step`, `group_by`, `filters`, `segment`, `compare_to`, `sort`, `limit`, `next` | | Numbers over dates you choose: players, retention, playtime, store visits, downloads, browser plays, sales and custom events. At most 200 rows, `next` reads on |
| `query_retention` | `uid`, optional `days`, `rolling`, `cohort`, `from`, `to`, `group_by`, `filters`, `segment`, `compare_to`, `next` | | How many new players came back 1, 3, 7, 14 or 30 days later |
| `query_cohorts` | `uid`, optional `from`, `to`, `group_by`, `column`, `last_column`, `value`, `event`, `start_event`, `return_event`, `view`, `filters`, `segment`, `limit`, `offset` | | Follow groups of players from their start, by date, first build, country, platform or source: who came back, sessions, playtime, revenue or an event for each player |
| `list_analytics_metrics` | | | The numbers `query_analytics` can answer |
| `list_analytics_dimensions` | `uid`, optional `name`, `source`, `event`, `search`, `from`, `to`, `limit`, `offset` | | The fields that split or filter the numbers. With `name` the values of that field, most used first |
| `get_analytics_coverage` | `uid` | | Which days have numbers, and how far back the plan shows |
| `compare_games` | optional `from`, `to`, `limit`, `offset` | | All your games side by side, with the change since the period before |
| `get_account_analytics` | optional `offset` | | Store numbers of all your games together, and per game |
| `get_analytics_alerts` | `uid` | | Alerts about player numbers, which are open, and the weekly report |
| `set_analytics_alerts` | `uid`, optional `rules`, `no_events`, `retention_drop`, `refused_events`, `email_owner` | | Change the alerts. `rules` is the whole list |
| `set_weekly_report` | `uid`, `email` or `discord` | | Turn the weekly report on or off |
| `get_achievements` | `uid` | | Achievement definitions and writers |
| `set_achievements` | `uid`, `achievements` | mcp:catalog.write | Replaces the achievement list |
| `get_stats` | `uid` | | Integer stats, op, and writers |
| `set_stats` | `uid`, `stats` | mcp:catalog.write | Replaces the stat list |
| `get_funnels` | `uid` | | Legacy name for allowed custom events and writers |
| `set_funnels` | `uid`, `funnels` | mcp:catalog.write | Legacy name for replacing allowed custom events (works on Free plan too) |
| `list_funnels` | `uid` | mcp:analytics.read | Lists built-in (`builtin:first_session`, `builtin:store_to_play`) and saved multi-step ordered conversion funnels |
| `query_funnel` | `uid`, `funnel_uid` or `steps`, optional `order_mode`, `window_seconds`, `count_unit`, `from`, `to`, `origin`, `build`, `country`, `platform`, `first_build`, `segment`, `breakdown`, `compare_builds` | mcp:analytics.read | Runs an ordered funnel query with exact numerator/denominator rates, drop-off, time between steps, breakdowns, and build comparison |
| `create_funnel` | `uid`, `name`, `steps`, optional `description`, `order_mode`, `window_seconds`, `count_unit` | mcp:analytics.write | Saves a custom ordered conversion funnel (2 to 10 steps) |
| `delete_funnel` | `uid`, `funnel_uid`, `confirm` | `mcp:analytics.write` or `mcp:write` | Delete a saved custom conversion funnel by funnel_uid. Ask the caller first, then set `confirm` to true. Deletion also requires the game owner's approval. Raw analytics events stay. Built-in funnels cannot be deleted. Requires `mcp:analytics.write` or `mcp:write`. |
| `get_event_definitions` | `uid` | mcp:analytics.read | Custom analytics events, their fields and the last ten versions |
| `set_event_definition` | `uid`, `event_name`, `fields`, `warn_only`, `aggregations` | mcp:analytics.write | Adds or changes one event |
| `set_event_definitions` | `uid`, `definitions`, `confirm_remove` | `mcp:analytics.write` or `mcp:write` | Replace the whole list of custom analytics events. Covered by `mcp:analytics.write`. When that would remove a definition that is not named in `confirm_remove`, nothing is changed and the names are returned: ask the person, then call again with those names. To change one event use set_event_definition. Removing definitions also requires the game owner's approval. |
| `restore_event_definitions` | `uid`, `version_uid`, `confirm` | `mcp:analytics.write` or `mcp:write` | Go back to an earlier version of a game's custom analytics events. Covered by `mcp:analytics.write`. Call it without `confirm` first to see what would be added, changed and removed. Removing definitions also requires the game owner's approval. |
| `get_event_results` | `uid`, `event_name`, `days`, `build`, `origin` | mcp:analytics.read | Counts by day and build, numbers of each field, and events that did not fit |
| `list_event_schemas` | `uid` | mcp:analytics.read | Custom event schemas, built-in event catalog (`builtin_events`), field types, aggregations, and storage usage |
| `list_event_references` | `uid`, optional `entity_type` | mcp:analytics.read | Registered reference entities (items, levels, enemies) and storage usage |
| `upsert_event_schema` | `uid`, `event_name`, `fields`, optional `description`, `enabled`, `warn_only`, `aggregations`, `confirm` | mcp:analytics.write | Safely adds or updates one schema; `confirm: false` runs a dry-run preview first, `confirm: true` saves |
| `delete_event_schema` | `uid`, `event_name`, optional `confirm` | `mcp:analytics.write` or `mcp:write` | Remove one custom event schema. Leave `confirm` false for a preview that saves nothing. After the caller confirms, send `confirm` true to delete the schema. Deletion also requires the game owner's approval. Other definitions stay unchanged. Requires `mcp:analytics.write` or `mcp:write`. |
| `set_event_references` | `uid`, `references`, optional `dry_run` | mcp:analytics.write | Upserts up to 500 reference entities with names, categories, optional https `image_url`, and attributes |
| `list_recent_events` | `uid`, optional `event`, `build`, `platform`, `session`, `origin`, `test_only`, `own_first`, `sent_via`, `from`, `to`, `limit`, `before` | mcp:analytics.read | Newest stored analytics events, filtered by event, build, session, or test runs |
| `get_event_refusals` | `uid`, optional `days`, `build`, `origin`, `kind` | mcp:analytics.read | Refused events and telemetry batches with reasons, typo suggestions, and fixes |
| `validate_events` | `uid`, `events`, optional `build_id`, `writer`, `partial` | mcp:analytics.read | Dry-run checks 1 to 100 sample events without saving or counting refusals |
| `check_analytics_setup` | `uid` | mcp:analytics.read | App id, builds, last event/session/test run, SDK version, refusals, and `missing_steps` |
| `get_level_report` | `uid`, `from`, `to`, `days`, `build`, `compare_build`, `country`, `platform`, `world`, `origin` | mcp:analytics.read | Per-level completions, fails, drop-offs, win share, attempts, time to win, score spread, and two-build comparison |
| `get_ad_report` | `uid`, `from`, `to`, `days`, `build`, `country`, `platform`, `network`, `ad_type`, `placement`, `origin`, `source` | mcp:analytics.read | Ad impressions, fill share, CTR, reward share, failure reasons, and separate estimated ad revenue by network, format, placement, and platform |
| `query_analytics_histogram` | `uid`, `of` (`playtime`, `sessions`, `earnings` or `event_field`), optional `event`, `field`, `from`, `to`, `filters`, `segment` (for `playtime` and `sessions`) | mcp:analytics.read | How a number is spread over players, buyers or events, with the average, the middle value and the share of the top tenth. Earnings need the owner or a manager |
| `list_player_groups` | `uid` | mcp:analytics.read | The ready-made and saved groups of players, with rules, size and time. Send the uid of one as `segment` to `query_analytics`, `query_analytics_histogram`, `query_funnel`, `query_retention` or `query_cohorts` |
| `set_player_group` | `uid`, optional `group_uid`, `name`, `rules` | mcp:analytics.write | Saves a group of players by rules, or changes one |
| `delete_player_group` | `uid`, `group_uid`, `confirm` | `mcp:analytics.write` or `mcp:write` | Delete a saved group of players. Saved views that use it stop working. The deletion cannot be undone. Ask the caller first, then set `confirm` to true. Deletion also requires the game owner's approval. Requires `mcp:analytics.write` or `mcp:write`. |
| `start_analytics_export` | `uid`, optional `from`, `to`, `format`, `event`, `build_id`, `origin` | mcp:analytics.write | Makes a file with every event of the days you choose. The events never appear in the answer |
| `get_analytics_export_status` | `uid`, `export_uid` | mcp:analytics.read | State and size of an export, and once it is done a private download link that works for 15 minutes |
| `list_analytics_exports` | `uid` | mcp:analytics.read | The latest exports, and a warning when old events will soon be deleted |
| `list_experiments` | `uid`, optional `status` | mcp:analytics.read | The A/B tests of a game with goal, versions and state |
| `get_experiment_results` | `uid`, `experiment_uid` | mcp:analytics.read | Players and goal for each version, the difference from the normal version with its certainty, and how many players are still missing |
| `create_experiment` | `uid`, `name`, `goal_metric`, `variants`, and optional limits and dates | mcp:analytics.write | Saves a test, and starts it with `start_now`. Send `dry_run: true` first, then `confirm: true`. A test on prices is refused |
| `promote_experiment_winner` | `uid`, `experiment_uid`, `winning_variant`, optional `note` | mcp:analytics.write | Ends a test and makes a version the normal setting for everybody. Send `dry_run: true` first, then `confirm: true` |
| `list_saved_analytics` | `uid` | mcp:analytics.read | The saved charts and dashboards you may see, and the four ready-made dashboards |
| `get_analytics_view` | `uid`, `view_uid`, optional `from`, `to` | mcp:analytics.read | The numbers of a saved chart now. At most 200 rows. `notes` says what to tell the person |
| `get_analytics_dashboard` | `uid`, `dashboard_uid` | mcp:analytics.read | The charts of a dashboard in their order, with size and question, and its `revision` |
| `set_analytics_view` | `uid`, optional `view_uid`, `name`, `chart`, `shared`, `metrics` or `histogram`, `days` or `from` and `to`, `step`, `group_by`, `filters`, `segment`, `compare_to`, `limit` | mcp:analytics.write | Saves a chart, or changes one with `view_uid`. What is left out stays, but `metrics` or `histogram` replaces the whole question |
| `set_analytics_dashboard` | `uid`, `name`, `shared`, `items`, optional `dashboard_uid` with `revision` | mcp:analytics.write | Makes a dashboard, or replaces the name, charts and order of one. An old `revision` is refused |
| `delete_analytics_view` | `uid`, `view_uid`, `confirm` | `mcp:analytics.write` or `mcp:write` | Delete a saved view. This removes it from every dashboard and disables its public link. The deletion cannot be undone. Ask the caller first, then set `confirm` to true. Deleting a shared view also requires the game owner's approval. Requires `mcp:analytics.write` or `mcp:write`. |
| `delete_analytics_dashboard` | `uid`, `dashboard_uid`, `confirm` | `mcp:analytics.write` or `mcp:write` | Delete a saved dashboard. Its views stay saved. The deletion cannot be undone. Ask the caller first, then set `confirm` to true. Deleting a shared dashboard also requires the game owner's approval. Requires `mcp:analytics.write` or `mcp:write`. |
| `revoke_analytics_public_link` | `uid`, `view_uid` | mcp:analytics.write | Takes back the public link of a chart. A person makes one on the website |
| `get_economy_report` | `uid`, `from`, `to`, `days`, `build`, `country`, `platform`, `currency`, `source`, `origin` | mcp:analytics.read | Per-currency and item earned/spent/held totals, reference names/images, lifecycle & level splits, exploit warnings, and typo hints (informational only) |
| `get_presence_writers` | `uid` | | Who may set the short presence status |
| `set_presence_writers` | `uid`, `writers` | mcp:catalog.write | Replaces that list |
| `list_server_keys` | `uid` | | Game server key names, prefixes, roles, scopes and last use. No secrets |
| `list_items` | `uid`, optional `cursor` | mcp:read | One page of item definitions. `next` is the following page |
| `create_item` | `uid`, `itemdef_id`, `name`, `platform_type` | mcp:catalog.write | Creates a definition. `unique` is only set here |
| `update_item` | `uid`, `itemdef_id` and the fields to change | mcp:catalog.write | Edits a definition. `unique` cannot change |
| `give_items` | `uid`, `itemdef_id`, `quantity`, `request_id`, `recipients` | mcp:catalog.write | Gives copies by handle or email. At most 100 items |
| `list_item_sets` | `uid`, optional `cursor` | | One page of named sets. Bonuses are stored, not applied |
| `upsert_item_set` | `uid`, `name` | mcp:catalog.write | Creates or replaces a named set |
| `sync_item_schema` | `uid`, `mode` | mcp:steam.manage | sync, overwrite, or addon. Does not move player items |
| `set_inventory_flags` | `uid`, `confirm` | mcp:steam.manage | Turns inventory or transfers on. Neither can be turned off |
| `list_mint_keys` | `uid`, optional `cursor` | mcp:keys.manage | One page of mint key names and prefixes |
| `request_mint_key` | `uid`, `name` | mcp:keys.manage | Returns the 128-character secret once. It can mint, set stats, socket, unsocket, and use |
| `rename_mint_key` | `uid`, `key_id`, `name` | mcp:keys.manage | Renames a live mint key |
| `revoke_mint_key` | `uid`, `key_id` | mcp:keys.manage | Revokes a mint key |
| `request_server_key` | `uid`, `role`, optional `name`, `scopes` (`game`, `reports`) | | Returns a game_server or private_server secret once. `reports` lets a server send crashes, events and bug reports |
| `revoke_server_key` | `uid`, `key_id` | | Revokes one game server key |
| `get_web_player` | `uid` | | Browser player settings, including the Discord application id, public key, and share links |
| `set_web_player` | `uid` | `enabled`, `full_build_id`, `demo_build_id`, `width`, `height`, `fullscreen`, `mobile`, `click_to_play`, `hide_branding`, `start_fullscreen`, `embed_enabled`, `embed_domains`, `discord_enabled`, `application_id`, `public_key`, `share_build_id`, `share_enabled` | Choose the full build, an optional demo, the player size, branding, fullscreen launch, embed settings, and Discord activity hosting. Pair `share_build_id` with `share_enabled`. An empty string clears `full_build_id`, `demo_build_id` or `embed_domains`. To replace a build offer, send `offer_build_id`, `for_sale`, `price_cents`, `is_demo`, `embed_supported` and `platforms` together. Include false, zero and empty values explicitly. Hosting stays off unless `discord_enabled` is set, and it still requires the player to be on plus both values. Needs mcp:build.write |
| `add_connect_host` | `uid`, `host` | `wildcard`, `port`, `scheme` | Save an outbound connect host for the browser player and return its DNS TXT verification token. Needs mcp:build.write |
| `verify_connect_host` | `uid`, `host_id` | — | Check the DNS TXT record for a saved outbound connect host and mark it verified. Needs mcp:build.write |
| `remove_connect_host` | `uid`, `host_id`, `confirm` | `mcp:build.write` or `mcp:write` | Remove one outbound hostname. Ask the caller first, then set `confirm` to true. Removal also requires the game owner's approval. The developer can add the host again. Requires `mcp:build.write` or `mcp:write`. |
| `set_host_fetch` | `uid`, `build_id`, `enabled` | `rotate` | Turns on, turns off, or rotates the file URL a host uses to download one web build. TikTok, Douyin, WeChat, YouTube, Reddit, Newgrounds, CrazyGames, Poki, Meta, and GameDistribution can have one. Discord, Telegram, Steam, GOG, Epic, and itch do not. The player server does not return this URL |
| `list_game_crashes` | `uid`, optional `group`, `build_id`, `origin`, `since`, `code`, `same_install_as`, `scene`, `country`, `limit`, `next` | | Crash reports, newest first, up to 100 a page; follow `next`. `chauffeur crashes pull` saves them for automation |
| `get_crash` | `uid`, `crash_id` | | One crash with metadata, analysis, and stack availability |
| `get_crash_stack` | `uid`, `crash_id`, optional `offset` | | One page (16 KiB at most) of a crash's stackwalk as text; follow `next_offset` |
| `request_crash_download` | `uid`, `crash_id`, `kind` (`dump`, `log`, or `stack`; default `dump`) | | Private download URL valid for 1 hour |
| `request_symbol_download` | `uid`, `build_id`, `symbol_uid` | | Private download URL for one Breakpad symbol file (from `list_build_symbols`), valid for 1 hour. `chauffeur builds symbols pull` fetches them all |
| `request_build_file_download` | `uid`, `build_id`, `file_uid` | | Short-lived private download URL for one scanned file of a build (from `list_game_builds`); web builds are not downloaded. `chauffeur builds files pull` fetches them all |
| `get_deploy_info` | `uid` | | Upload, crash, and events URLs, recent builds, and env var names. get_deploy_info lists the short code only. It does not include the access token or the secret |
| `list_game_builds` | `uid` | | Up to 50 builds. Each `build_id` is the `X-Build-Id` for crash reporters |
| `delete_build` | `uid`, `build_id` | write | Deletes one build after the owner approves. A public game must keep a clean build |
| `add_game_admin` | `uid`, `invite` | write | Invites an admin. Owner only, and the owner approves |
| `remove_game_admin` | `uid`, `admin_id` | write | Removes an admin. Owner only |
| `delete_game` | `uid` | write | Website only: refused with `4083` over MCP |
| `get_game_build` | `uid`, `build_id` | | One build with its files and crash reporter headers |
| `list_mcp_keys` | none | account | MCP API key prefixes. Secrets are never returned |
| `request_mcp_key` | `idempotency_key` | account, write | Issue a new MCP API key and invalidate every previous one. Waits for the human's approval, then returns the secret once |
| `request_deploy_key` | `uid`, `idempotency_key` | write | Creating a new deploy key replaces the previous one. Uploads that used the old key stop working. Returns both values once, after the project owner approves. The access token can be copied later from the Deploy keys tab. The secret cannot |
| `list_channels` | `uid` | | Channel pointers (stable, beta, dev, custom), expiry, beta subscribers, and history |
| `promote_build` | `uid`, `channel`, `build_id`, `expires_in_hours`, `idempotency_key` | write | Point a channel at a clean build. `stable` waits for the human's approval |
| `rollback_channel` | `uid`, `channel`, `app` | write | Move one app's channel back to its previous build. `app` is needed when several apps are on the channel: `main` or the app id from `list_channels`. `stable` waits for the human's approval |
| `list_crash_groups` | `uid`, `search`, `assignee`, `status`, `build_id`, `os`, `origin`, `scene`, `country`, `since`, `until`, `sort`, `page`, `limit` | `mcp:crash.read` | Crash groups by cause, most recently seen first, up to 100 a page (`next_page`), with status, counts per build and a sample crash id |
| `get_crash_group` | `uid`, `group` | `mcp:crash.read` | One group: status, frames, builds, assignee, note, history and `revision` |
| `list_crash_installs` | `uid`, `group`, `build_id`, `since`, `page`, `limit` | `mcp:crash.read` | The installations one group affects, newest first |
| `get_crash_overview` | `uid`, `days`, `build_id`, `os`, `scene`, `origin` | `mcp:crash.read` | Crashes of the last 7, 14 or 30 days against the days before, with the largest, new and returned groups |
| `get_crash_setup` | `uid` | `mcp:crash.read` | Which parts of crash reporting have worked, and what was refused in the last week |
| `get_crash_usage` | `uid` | `mcp:crash.read` | Crash reports of the last 24 hours against the daily limits, and refused reports with the reason |
| `list_play_sessions` | `uid`, optional `ending`, `build_id`, `version`, `platform`, `origin`, `since`, `until`, `sort`, `page`, `limit` | `mcp:crash.read` | Runs of the game, how each ended, and the share without a crash. Empty until the game sends sessions |
| `get_play_session` | `uid`, `session` | `mcp:crash.read` | One run with its crashes, and with its events (`mcp:analytics.read`) and bug reports (`mcp:bugs.read`), in order |
| `list_script_errors` | `uid`, `status`, `build_id`, `os`, `origin`, `since`, `until`, `sort`, `page`, `limit` | `mcp:crash.read` | Script errors that did not end the game, by place, with the stack, counts per build and runs. Not part of any crash number |
| `get_script_error` | `uid`, `error` | `mcp:crash.read` | One script error: stack, builds, systems, status, assignee, note, history and `revision` |
| `update_script_error` | `uid`, `error`, `revision`, `status`, `fixed_build_id`, `ignored_until`, `ignore_events`, `assignee`, `note` | `mcp:crash.write` | Changes status (`open`, `fixed`, `ignored`), assignee or note. Only when the person asks |
| `update_crash_group` | `uid`, `group`, `revision`, `status`, `fixed_build_id`, `ignored_until`, `ignore_events`, `assignee`, `note`, `origin` | `mcp:crash.write` | Changes status (`open`, `fixed`, `ignored`), assignee or note, or corrects who sent the reports. Only when the person asks |
| `list_classes` | none | account | Teacher status, schools and classes, with what each class allows AI tools to read |
| `get_class_status` | `class` | account | Projects and milestones of one class by team. Needs `ai_rule` `allowed` |
| `get_class_reports` | `class` | account | Open crash groups and bug tickets of one class. Needs `ai_rule` `diagnose` or `allowed` |
| `list_metrics` | `uid` | `mcp:analytics.read` | Performance metrics with units, and the scenes and GPU families you can filter by |
| `query_metrics` | `uid`, `metric`, `statistic`, `step`, `group_by`, `build`, filters, `next` | `mcp:analytics.read` | One metric over time, at most 100 points a page |
| `compare_builds` | `uid`, `build_a`, `build_b`, `metrics`, filters | `mcp:analytics.read` | Launch health, metrics and new crash groups of two builds |
| `find_performance_issues` | `uid`, `metric`, `worst`, `build`, filters | `mcp:analytics.read` | Worst scenes, GPU families and single windows |
| `get_crash_reporter` / `set_crash_reporter` | `uid`, and for set: `enabled`, `web_errors`, `webhooks`, `redact_fields`, `refresh_signing_key` | `mcp:crash.read` / `mcp:crash.write` | Per-game crash webhooks. `web_errors` is a separate switch: the browser player asks players for error reports. `redact_fields` replaces the list of up to 50 field names that are removed from every new crash report. The signing key is never returned by `get_crash_reporter` and is not the bug reporter key |
| `get_build_provenance` | `uid`, `file_uid` | | Uploader, deploy key reference, upload time, checksum, and scan history of a file |
| `list_reviews` | `uid`, `unreplied`, `page` | | Player reviews with the summary (enjoyed, quality average and counts, would play with friends) |
| `reply_to_review` | `uid`, `review_uid`, `text` | write | Public reply to a review; empty text removes it |
| `list_bug_tickets` | `uid`, `status`, `origin`, `page` | | 50 tickets a page. Follow `next_page`. `has_screenshot` and `has_log` mark files |
| `get_bug_ticket` | `uid`, `bug_uid` | | One ticket |
| `request_bug_screenshot` | `uid`, `bug_uid` | | One-hour link, not the image |
| `get_bug_log` | `uid`, `bug_uid`, `offset` | | One log page. Follow `next_offset` |
| `update_bug_ticket` | `uid`, `bug_uid`, `status` (`open`, `fixed`, `unidentified`, `closed`) | `mcp:bugs.write` | Set status. Closed stays silent in the game |
| `get_bug_reporter` / `set_bug_reporter` | `uid`, and for set: `enabled`, `daily_cap`, `webhooks`, `refresh_signing_key` | `mcp:bugs.read` / `mcp:bugs.write` | Per-game in-game reporter. The signing key is unique to the game, is never returned by `get_bug_reporter`, and `refresh_signing_key` returns the new key only |
| `get_review_reporter` | `uid` | `mcp:write` or `mcp:catalog.write` | New-review webhooks: enabled, webhook URLs, and last delivery status. The signing key is never returned. The key is not the sale, crash, or bug reporter key |
| `set_review_reporter` | `uid`, optional `enabled`, `webhooks`, `refresh_signing_key` | `mcp:catalog.write` | Turns new-review webhooks on, replaces up to five https URLs, or refreshes the signing key. An edit or a delete does not send |
| `get_sale_reporter` | `uid` | `mcp:money` | Sale and refund webhooks: enabled, webhook URLs, and last delivery status. The signing key is never returned. The key is not the review, crash, or bug reporter key |
| `set_sale_reporter` | `uid`, optional `enabled`, `webhooks`, `refresh_signing_key` | `mcp:money` | Turns sale and refund webhooks on, replaces up to five https URLs, or refreshes the signing key |
| `get_steam_auth` | `uid` | `mcp:read`, `mcp:steam.manage` or `mcp:write` | Read the Steam app ID and sign-in status. The response indicates whether secrets are present without returning their values. |
| `set_steam_auth` | `uid`, optional `app_id`, `web_api_key`, `ticket_secret`, `enabled`, `confirm`, `auto_license` | `mcp:steam.manage` or `mcp:write` | Set the game's Steam app id, Web API key and ticket secret, or change Steam sign-in settings. Changes require the game owner's approval. The secrets are write-only. To disable Steam sign-in, set enabled to false and `confirm` to true. This deletes both secrets, clears `auto_license` and revokes Steam sessions. The app id stays. Turning on `auto_license` requires Steam sign-in to be enabled. |
| `unlink_steam` | `uid`, `confirm` | `mcp:steam.manage` | Unlinks Steam. `confirm` only after the human agrees |
| `rotate_steam_key` | `uid`, `confirm` | `mcp:steam.manage` | Replaces the Web API key. The new key is returned once |
| `resync_steam` | `uid`, `confirm`, optional `groups`, `web_api_key` | `mcp:steam.manage` | Imports the chosen groups again |
| `import_steam` | `app_id`, `web_api_key`, optional `uid`, `groups`, `enable_auth`, `ticket_secret`, `auto_license`, `on_behalf_of_user`, `agent_assumes_responsibility` | developer | Imports a Steam store page into a new draft or an existing listing. Price, press, and images are skipped unless named in `groups`. Both delegation flags are required |
| `set_anonymous_downloads` | `uid`, `enabled`, `confirm_no_license` | `mcp:write` | Anonymous downloads, the full web build, and the web demo for signed-out visitors. Turning them on needs the human's confirm, and a free game |
| `list_copyright_notices` | none | | Paid copyright (DMCA) notices about the account's content, with status and how many of its links each names |
| `get_copyright_notice` | `uid` | | One notice: claimant, work, statements, the account's named links, staff messages, decision, and `reply_to`. Read only; the human replies by email with the reference in the subject |
| `get_game_chat` | `uid` | | The game's IRC channel (`irc_channel`), whether guests may join (`chat_guests`), and who is banned or muted with when each mute ends |
| `set_chat_guests` | `uid`, `guests` | write | Let people without a license join the channel; they can read but can't talk until they own the game |
| `ban_chat_user` | `uid`, `username` | write | Ban a user from the channel until unbanned; they are removed right away. The owner, admins, and `blazium` can't be banned. Only when the human asked |
| `unban_chat_user` | `uid`, `username` | write | Lift a chat ban |
| `suspend_chat_user` | `uid`, `username`, `minutes` (1-43200) | write | Mute a user for up to 30 days; they can still read. Only when the human asked |
| `unsuspend_chat_user` | `uid`, `username` | write | Lift a chat mute |
| `declare_dependency` | `uid`, `target_uid`, `kind`, `remove` | write | Link to another public listing: `uses`, `supports`, or `made_with` |
| `list_dependents` | `uid` | | What a listing uses and which listings use it, plus license kind and compatibility |
| `declare_engine_compat` | `uid`, `compat` | write | Replace the engine version ranges (engine, min/max version, renderer, platform) |
| `declare_license` | `uid`, `license_kind` | write | `cc0`, `cc-by`, `cc-by-sa`, `paid`, `source-available`, or `proprietary` |
| `create_key_pool` | `uid`, `name`, `campaign` | write | A named pool for redeemable game keys |
| `grant_keys` | `uid`, `pool`, `n`, `campaign`, `idempotency_key` | write | Create 1-5000 keys; returns a one-time `csv_url` (1 hour). Over 100 needs the owner's approval |
| `create_gift_link` | `uid`, `pool`, `note` | write | A single-use redeem link for one person, shown once |
| `list_key_pools` | `uid` | | Pools with size, redeemed, unredeemed, and gift link counts |
| `validate_listing` | `uid` | | Listing check (errors block going public), current taxonomy, and allowed values |
| `schedule_release` | `uid`, `release_at` | write | Set when the page goes public by itself (a time with an offset, up to one year ahead); an empty string cancels, leaving it out reads it |
| `game_setup_walkthrough` | `uid` | | Read-only setup steps, failing listing checks, field limits, `next_tool`, `developer_ready` and `developer_next_step`, and the release step (`promote_build`). It does not change the game and does not return secrets |
| `update_game_taxonomy` | `uid`, `genres`, `tags`, `tone`, `inputs`, `content_warnings`, `engines`, `session_bucket`, `net`, `players_min`, `players_max`, `authorship`, `authorship_credit`, `ai_uses`, `ai_use_note` | write | Set the taxonomy, the made-with label (`human`, `human_agent`, `agent_heavy`, empty clears; credit up to 120 characters), and the generative AI disclosure (`art`, `audio`, `code`, `text`, `voice`, `runtime`; empty list means none); only passed fields change |
| `set_similar_games` | `uid`, `games` | write | Replace the similar titles (up to 10) |
| `set_media` | `uid`, `kind` (`cover`, `thumbnail`, `gallery`) | write | Returns the `chauffeur media` commands and image limits (PNG, JPEG, GIF, WebP, sniffed from the file). Wide images need width/height between 1.70 and 1.85. Thumbnail 1280x720 recommended, 960x540 to 1920x1080, 5 MB. Cover 1024x576 recommended, 1024x576 to 2048x1152, 8 MB. Screenshot 1920x1080 recommended, 1280x720 to 2048x1152, 10 MB. Avatar 256x256 to 512x512, square (0.95 to 1.05), 2 MB, on the account settings page. MCP never uploads images |
| `scan_status` | `uid` | | Virus-scan state and history per build file, and files removed for failing the scan |
| `list_oauth_apps` | `uid` | mcp:read | Sign-in applications and whether another one can be created. Never returns a secret |
| `create_oauth_app` | `uid`, `name`, `redirects`, `email` | mcp:write | Creates a sign-in application. The secret is shown once |
| `update_oauth_app` | `uid`, `app_id` | mcp:write | Changes the name, redirect URLs, or email flag |
| `rotate_oauth_app_secret` | `uid`, `app_id` | mcp:write | Replaces the secret. The new one is shown once |
| `delete_oauth_app` | `uid`, `app_id` | mcp:write | Deletes the application |

## Events

The same feed as `events/list`, `events/poll`, `events/stream`, `events/subscribe` and `events/unsubscribe` ([docs](https://docs.blazium.games/docs/mcp/events)). They answer only while events are turned on; `initialize` then lists `io.modelcontextprotocol/events`.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `list_event_subscriptions` | optional `uid` | | This account's webhook subscriptions: event, game, callback host, agent, last delivery, active. Never a callback URL or secret |
| `list_game_events` | `uid`, optional `event` (`analytics.first_event`, `bug.created`, `crash.created`, `sale.completed`, `refund.created`, `review.created`, `application.created`, `build.scanned`), `cursor` | the event's read scope | The `events/poll` answer for one game. No cursor starts from now; pass the returned `cursor` next time |
| `revoke_event_subscription` | `sub_id` | | Stops one webhook subscription. `events/subscribe` makes a new one |

## Tools, mods and press

A tool, mod or plugin names the game it is for with `parent` on `create_game` or `update_game`: `{"game": "uid-or-vanity"}` for a listing on Blazium Games, or `{"external_name": "...", "external_url": "https://..."}` for one that isn't. The parent's store page lists it under **Tools and utilities** or **Mods and plugins**.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `set_mod_settings` | `uid`, `install_path`, `loader`, `instructions`, `game_min_version`, `game_max_version` | write | Mods and plugins only (`4234` otherwise). Relative install path, lowercase loader slug (for example `bepinex`), markdown instructions up to 8000 characters, and the versions of the parent game it was made for. A field you leave out stays, and an empty text clears it |
| `get_press_kit` | `uid` | | The press kit behind the listing's `/press` page and `press.zip` |
| `set_press_kit` | `uid`, `release_date`, `website_url`, `wiki_url`, `press_email`, `trailer_url`, `history`, `features`, `awards`, `links`, `quotes`, `credits` | write | Save the press kit; omitted fields stay, a list you send replaces that whole list, so read it with `get_press_kit` first. https links only; up to 20 features, awards, links and quotes, and 50 credits |
| `hide_community_tag` | `uid`, `tag`, `show` | write | Hide a player-suggested tag from the store page, or show it again with `show`. Without `tag`, lists every suggestion with its vote count |
| `get_store_links` | `uid` | | The listing's links to its pages on other stores (shown as "Also on"), and every supported store with its allowed hosts |
| `set_store_links` | `uid`, `store_links` (`platform`, `url`) | write | Replace every store link; omitted stores are removed, so read them with `get_store_links` first. One per store (`steam`, `gog`, `epic`, `itch`, `humble`, `microsoft`, `playstation`, `nintendo`, `apple`, `google_play`, `gamejolt`), each an https link on that store's own site |

## Builds, health and editions

MCP never uploads files: builds, symbols and store images go through the chauffeur CLI with the game's deploy key.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_build_health` | `uid` | | Per-build devices, share of devices without a crash (`crash_free_rate`), share of ended sessions without a crash (`crash_free_session_rate`, from 20 `sessions`), boot-ok and crash-on-boot counts, median session and band over 30 days, counted in devices (`excellent`, `healthy`, `mixed`, `problematic`, or `unrated` until enough devices report). `public_band` counts signed-in holders only, and is the band the store uses |
| `list_build_symbols` | `uid`, `build_id` | | Breakpad symbol files for a build, plus the `chauffeur symbols` command |
| `delete_build_symbols` | `uid`, `build_id`, `symbol_uid` | write | Delete one symbol file, or all of them when `symbol_uid` is empty |
| `upload_symbols_info` | `uid`, `build_id` | | The exact `chauffeur symbols` command and limits for a build. Uploads nothing |
| `bundle_check` | `uid`, `build_id` | | Informational: store asset packs found inside the build and whether each is `owned`, `licensed`, `attribution`, or `unlicensed` |
| `mod_compat` | `uid` (a mod), `game` | | The mod's engine compatibility against each supported game's current builds, and the parent game's version when the mod names versions: `compatible`, `incompatible`, or `unknown`, with `reason` `engine` or `game_version` |
| `list_skus` | `uid` | | Editions with slug, kind, price, active flag, order, and bundle listings |
| `upsert_sku` | `uid`, `sku_uid`, `slug`, `name`, `description`, `kind`, `price_cents`, `bundle_asset_uids`, `active`, `access_only`, `sort_order` | write | Create an edition, or replace one when `sku_uid` is set. Kinds: `standard`, `deluxe`, `alpha_access`, `beta_access`, `bundle`. `alpha_access` and `beta_access` each include only that channel, and the full game unless `access_only` is `true`. Up to 8; the listed price follows the cheapest active one with the full game |
| `delete_sku` | `uid`, `sku_uid` | write | Retire an edition; owners keep it |

## Advertising tools

Public ad delivery and card payments are off. Listing a tool does not turn them on.

- `get_game_ads` Read advertising settings, available formats, floors in US cents per thousand views and test mode for one game. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `list_ad_placements` Read the game's advertising placements, formats and minimum prices. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `update_game_ads` Change only the supplied game advertising settings. Only the owner can change them. Marking a game as made for children turns off ads. Only the website can remove this designation. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `upsert_ad_placement` Create or replace one advertising placement. The game owner sets the formats, minimum price and enabled state. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `set_game_ads_kill_switch` The game owner can stop all ads within a minute with `killed=true`. Set false to lift the stop without enabling disabled placements. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `get_game_ad_revenue` Read daily impressions, clicks and earnings in US cents for the last 1 to 365 days. The default is 30. Requires `mcp:write`. Class projects, education and games for children cannot use advertising.
- `list_ad_accounts` List the caller's advertising accounts, balances, categories, platforms and price limits. Requires a separate account-wide `mcp:ads` grant.
- `list_ad_campaigns` List campaigns and their status for an advertising account. Requires a separate account-wide `mcp:ads` grant.
- `get_ad_campaign` Read the settings and status of one advertising campaign. Requires a separate account-wide `mcp:ads` grant.
- `get_ad_campaign_report` Read impressions, clicks and spending in US cents for one campaign over the last 1 to 365 days. The default is 30. Requires a separate account-wide `mcp:ads` grant.
- `create_ad_campaign` Create a draft without reserving funds or submitting it. Use the advertiser site for media files. Money is in US cents. Requires a separate account-wide `mcp:ads` grant.
- `update_ad_campaign` Replace a draft or rejected ad, including its budget. No funds are reserved. The account owner approves each request on Blazium Games. Retry with the same `idempotency_key` only after approval. Requires a separate account-wide `mcp:ads` grant.
- `submit_ad_campaign` Submit a draft for staff review and reserve its budget. This does not approve the ad. The account owner approves each request on Blazium Games. Retry with the same `idempotency_key` only after approval. Requires a separate account-wide `mcp:ads` grant.
- `resume_ad_campaign` Resume a paused advertising campaign within its approved budget. The account owner approves each request on Blazium Games. Retry with the same `idempotency_key` only after approval. Requires a separate account-wide `mcp:ads` grant.
- `pause_ad_campaign` Pause a running advertising campaign. Requires a separate account-wide `mcp:ads` grant.
- `end_ad_campaign` Permanently end an advertising campaign. Confirm the campaign with the caller first. Requires a separate account-wide `mcp:ads` grant.

## Account and payments

Amounts are integer US cents. Agents pay only from the stored balance, and only after the human approves the quoted total. Workflow: `blazium-games-purchases`.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_account` | none | account | Email verification, timezone, balances, what the account may do (publish, upload, download, buy), and open website sign-in steps (`gate`, `legal_acceptance_required`, `legal_changes`, `setup_required`, `authenticator`) |
| `create_account` | `email`, `password`, optional `username`, `accept_legal`, `accept_developer_terms`, `on_behalf_of_user`, `agent_assumes_responsibility` | none | Creates an account. No bearer. On this server, `accept_developer_terms` turns developer mode on. `accept_legal` and `accept_developer_terms` count only with both responsibility flags set to true; send them when the human asked you to handle their account, otherwise ask the human first |
| `confirm_account` | `email`, `code` | none | Finishes signup with the email code and returns the first `bgames_mcp_` key once. No bearer |
| `list_agreements` | none | account | The agreements the account can accept (`terms-of-service`, `privacy-policy`, `developer-terms`), each with `version`, `sha256`, a summary, a link and `owed`. Also returns `next_gate`, `agent_can_clear`, `needs_approval`, `denied` and `human_only`. Read-only |
| `accept_agreement` | `agreements` (each `slug`, `version`, `sha256`; empty accepts everything owed), `on_behalf_of_user`, `agent_assumes_responsibility`, optional `idempotency_key` | account, write | Accepts agreements for the account holder. Naming the version and `sha256` means you only accept text you were shown; a changed text is refused with the current one. Needs both flags true and the human's delegation (see "Agents acting for the person" in auth.md) |
| `finish_account_setup` | `username`, `on_behalf_of_user`, `agent_assumes_responsibility`, optional `idempotency_key` | account, write | Finishes account setup. Use the username the human chose. A missing password is asked from the person on a form. Needs both flags and the human's delegation |
| `continue_account_setup` | `on_behalf_of_user`, `agent_assumes_responsibility`, optional `skip_authenticator`, `enable_developer_mode`, `idempotency_key` | account, write | Clears every step the human delegated, in order, and stops at the first one that needs the human, with a link. Set `skip_authenticator` or `enable_developer_mode` only when the human asked. Safe to call again |
| `disable_developer_mode` | `on_behalf_of_user`, `agent_assumes_responsibility` | account, write | Turns developer mode off. Refused while the account owns or helps run a project, or has active memberships. Developer server only |
| `enable_developer_mode` | `on_behalf_of_user`, `agent_assumes_responsibility`, optional `idempotency_key` | account, write | Turns developer mode on after the Developer Terms are accepted. Developer server only. Turn it off with `disable_developer_mode` |
| `request_email_code` | none | account, write | Email a verification code to the human |
| `verify_email` | `code` | account, write | Verify the email with the code the human read from their inbox |
| `set_timezone` | `timezone` | account, write | Replace the saved timezone with the human's IANA name, when it is empty or the human asks. Do not send the timezone of the machine running the agent. Unknown names: `4085` |
| `get_security_status` | none | account, read | Authenticator `state` (`on`, `skipped`, `not_chosen`), `enabled_at`, `skipped_at`, `recovery_codes_left`, and `email_code_alternative`. Enroll, replace, and turn-off stay on the website |
| `list_mcp_activity` | optional `game`, `tool`, `status`, `request_id`, `since`, `until`, `limit`, `cursor` | account, read | Tool calls this account's agents made over MCP, newest first, with outcome and request id. Kept 30 days |
| `skip_authenticator` | none | account | Records that the human chose not to set up an authenticator. Call it only when the human asked. Later sign-in uses `confirm_account` with the email code |
| `set_game_price` | `uid`, `price_cents` (0 or 99-50000), `donations_enabled` | write | Set price or donations. Owners and game admins only |
| `list_game_sales` | `uid` | | Sales, donations, refunds, and seller earnings for a game you manage |
| `get_approval` | `approval_id` | account | State of a purchase approval |
| `confirm_approval` | `approval_id`, `code` | account, write | Approve with the 6-digit code the human read from their email |
| `approve_request` | `approval_id`, `on_behalf_of_user`, `agent_assumes_responsibility` | account, write | Approve a waiting owner action yourself, for the person you act for. The owner is emailed. Then retry the original call with the same `idempotency_key` |
| `list_approvals` | optional `status` | account | Your approvals with who decided each (`owner`, `agent` or `staff`) |
| `start_payout_setup` | none | account, money | Returns the Earnings page (`/dashboard/earnings`) where the human starts Stripe payout setup. Developer accounts only |
| `get_payout_dashboard_link` | none | account, money | Returns the same Earnings page. The human opens the Express dashboard from there (`4095` before setup) |
| `cash_out` | `amount_cents` (at least 2500), optional `method` (`stripe`, `solana`, `paypal`) | account, money | Cashes out available earnings to the account's own payout method. PayPal can take up to 14 business days and `solana` up to 45 business days; Stripe USD is processed on weekdays from 8:00am to 5:00pm Pacific. Waits for the owner's approval and the owner is emailed. Sale earnings can be cashed out once that sale's refund window ends, 7 days after the sale |
| `get_payout_methods` | none | account, read | Stripe (`payouts_ready`), Stripe Crypto (`stripe_crypto`), Direct Solana (`solana`), PayPal (enabled, masked email), legacy crypto, default method, and `can_charge`. Any one ready method satisfies the payment requirement |
| `set_paypal_payouts` | `enabled`, `email` | account, money | Turns PayPal payouts on or off and sets the PayPal email. Up to 14 business days. Asks the owner first |
| `set_solana_payouts` | `enabled`, `address` | account, money | Turns direct Solana USDC payouts on (off by default) and sets the Solana address. Saved once only (a change gets `4083`), 48-business-hour payout hold on any change, up to 45 business days. Asks the owner first |
| `set_stripe_crypto_payouts` | `enabled`, optional `chain`, `address` | account, money | **Not available at the moment** (`5032`). Turns Stripe Crypto USDC payouts on and sets target chain/address. Saved once only (a change gets `4083`), 48-business-hour payout hold on any change, up to 45 business days. Asks the owner first |
| `set_crypto_payouts` | `enabled`, `chain`, `address` | account, money | Legacy USDC payout setting (off by default). Saved once only (a change gets `4083`), 48-business-hour payout hold on any change, up to 45 business days. Asks the owner first |
| `get_patron_status` | `developer` (optional) | read | The caller's patron memberships. No card data |
| `list_patrons` | `page` (optional) | read | Patrons of this developer |
| `get_patron` | `username` | read | One patron of this developer |
| `list_tiers` | none | read | Tiers and proposed game links |
| `create_tier` | `name`, `rank`, `price_cents`, `billing` | write | Rank, billing, and unlock stay fixed after create |
| `update_tier` | `uid`, optional `name`, `price_cents`, `active` | write | Hide a tier with `active` false |
| `delete_tier` | `uid`, `confirm` | write | Delete a creator's membership tier. A tier with any pending or active memberships cannot be deleted. Ask the caller first, then set `confirm` to true. Deletion also requires the creator's approval. |
| `list_posts` | `page` (optional) | read | Drafts and published posts |
| `create_post` | `title`, `status`, `visibility`, `tier_uids` | write | `visibility` is `public` or `tiers` |
| `update_post` | `uid` plus the create fields | write | Edit a post |
| `delete_post` | `uid`, `confirm` | write | Remove a creator's post. The public page will no longer display it. Ask the caller first, then set `confirm` to true. Deletion also requires the creator's approval. |
| `create_account` | `email`, optional `password`, `timezone` | none | Continue or Generate only when password is omitted. Enter a timezone or Use this machine when timezone is omitted |
| `login` | `email`, optional `password` | none | The person types the password. Generate is not offered. Elevated only after sign-in succeeds |
| `confirm_account` | `email`, `code` | none | Returns the first `bgames_mcp_` key once and elevates this connection |
| `elevate_session` | `key` | none | Signs this connection in with a saved key. No Authorization header |

Payout tools need `mcp:write` or `mcp:money`.

## Scripted API

Full reference: [Scripted API](https://docs.blazium.games/docs/scripted-api). MCP never uploads a pack; `chauffeur sapi publish` does, with the game's deploy key. Turning it on, activating a pack, deleting a secret, and a real `reset_sapi_data` wait for the owner's approval.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_sapi` | `uid` | | Enabled, anonymous calls, allowed origins, active pack per channel, plan limits, base URL, packs, and the publish command |
| `set_sapi` | `uid`, optional `enabled`, `anonymous_enabled`, `allowed_origins` | write | Only the fields you pass change. Turning it on waits for the owner's approval |
| `list_sapi_packs` | `uid` | | Checksum, channel, size, publisher, the channels each serves, and its logic list |
| `activate_sapi_pack` | `uid`, `checksum`, optional `channel` | write | Serves a stored pack on a channel (default `stable`). An empty checksum stops the channel. Also how you roll back |
| `get_sapi_logs` | `uid`, optional `logic`, `channel`, `level`, `request_id`, `since`, `until`, `cursor`, `limit` | | Stored script logs, oldest first. Follow `next_cursor`. Secret values are scrubbed |
| `get_sapi_usage` | `uid` | | Stored data, keys, players and leaderboard entries against the plan |
| `get_sapi_data` | `uid`, optional `scope`, `channel`, `user`, `prefix`, `after`, `limit` | | One page of keys and values in a scope, at most 200. Follow `next` |
| `set_sapi_data` | `uid`, `key`, `value`, optional `scope`, `channel`, `user`, `ttl` | write | Writes one value. Obeys the plan's write limits |
| `delete_sapi_data` | `uid`, `key`, `confirm`, optional `scope`, `channel`, `user` | `mcp:catalog.write` or `mcp:write` | Delete one Scripted API data key in the selected scope. Ask the caller first, then set `confirm` to true. Deletion also requires the game owner's approval. Requires `mcp:catalog.write` or `mcp:write`. |
| `reset_sapi_data` | `uid`, `scope`, optional `channel`, `user`, `prefix`, `dry_run`, `confirm` | write | Deletes many keys at once. A dry run counts and changes nothing; a real reset needs `confirm` |
| `get_sapi_config` | `uid` | | Remote config values per channel, and whether each is public |
| `set_sapi_config` | `uid`, `name`, optional `channel`, `value`, `public`, `delete`, `confirm` | `mcp:catalog.write` or `mcp:write` | Set or delete one Scripted API remote config value for a channel or every channel. Covered by `mcp:catalog.write`. To delete a value, ask the caller first and then set `delete` and `confirm` to true. Deletion also requires the game owner's approval. |
| `list_sapi_secrets` | `uid` | | Secret names per channel. Values are never returned |
| `set_sapi_secret` | `uid`, `name`, optional `channel`, `value`, `delete` | `mcp:keys.manage` or `mcp:write` | Store, replace or delete one write-only Scripted API secret. Every change requires the game owner's approval. Scripts read the secret with secrets.get. No tool returns its value. Requires `mcp:keys.manage` or `mcp:write`. |
| `list_sapi_schedules` | `uid` | | Scheduled logic, its cron and channel, and recent runs |
| `get_sapi_pack_files` | `uid`, optional `checksum` (64 characters, `active` or `latest`), `channel` | | The files of a stored pack with sizes and which are tests. Read-only |
| `get_sapi_file` | `uid`, `path`, optional `checksum`, `channel` | | The source of one file in a stored pack, so you can inspect the live scripts. Edit locally with `chauffeur sapi pull`, then `chauffeur sapi publish` |
| `get_sapi_features` | `uid` | | Each [feature and capability](https://docs.blazium.games/docs/scripted-api-features): enabled or not, what it needs, its plan, whether it is sensitive, and the link where the owner turns one on |
| `get_sapi_feature_history` | `uid` | | Who turned features on or off, and from where (dashboard, CLI, MCP, staff or migration) |
| `enable_sapi_feature` | `uid`, `feature`, `with_dependencies` | | Turns one feature on for a game you own. Needs feature management on (`manage_sapi_features`). A feature that needs others is refused unless `with_dependencies` is true. A sensitive feature (economy, items, inbox, lobby) returns `approval_required`: approve it with `approve_request`, then retry with the same `idempotency_key`. The owner is emailed. Owner only: an admin or a deploy key cannot |
| `manage_sapi_features` | `uid`, `dry_run` | | Turns on feature management for a game that still runs every feature. What it already uses stays on; `dry_run` lists it. Owner only |
| `disable_sapi_feature` | `uid`, `feature`, optional `cascade` | | Turns one feature off. Refused while an enabled feature needs it, unless `cascade` is true. Covered by `mcp:catalog.write` |
| `get_sapi_analytics` | `uid` | | Calls, errors, refusals (storage, rate, run budget, feature off) and latency per day and per logic |
| `get_sapi_audit` | `uid`, optional `limit`, `before` | | Every change to the Scripted API (packs, settings, features, data, config, secrets, staff stops) with who made it, newest first. Follow `next_before` for older entries |

## Remote config

Typed settings delivered to clients without sign-in (`GET /api/v1/public/config`), built on Scripted API public config. Write calls require a `dry_run=true` preview before calling again with `dry_run=false` and `confirm=true`, and refuse secret-like keys or values.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_remote_config` | `uid`, optional `include_history`, `limit` (1-50, default 20) | | Draft, live snapshot, version metadata, and optionally recent published versions |
| `set_remote_config` | `uid`, `settings`, optional `dry_run`, `confirm`, `publish`, `note` | write | Validates and updates the remote config draft (typed settings, targeting rules, schedules). Preview with `dry_run=true`, then save with `dry_run=false` and `confirm=true` (and optional `publish=true`). Refuses secret-like values. Covered by `mcp:catalog.write` |
| `publish_remote_config` | `uid`, optional `dry_run`, `confirm`, `note` | write | Publishes the saved draft into a new live version. Preview with `dry_run=true`, then pass `dry_run=false` and `confirm=true`. Covered by `mcp:catalog.write` |
| `rollback_remote_config` | `uid`, optional `target_version`, `dry_run`, `confirm`, `note` | write | Rolls back live remote config in one step to the previous version (`target_version` omitted or `0`) or a chosen historical version. Preview with `dry_run=true`, then pass `dry_run=false` and `confirm=true`. Covered by `mcp:catalog.write` |

## Lobby data

The store of games_slobby, separate from the Scripted API's data and with the same shape. Free has a small quota; Grow and Scale have more. A real `reset_lobby_data` waits for the owner's approval, as does deleting a lobby secret.

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `get_lobby_data` | `uid`, optional `scope` (`global`, `channel`, `user`, `lobby`), `channel`, `user`, `lobby`, `prefix`, `after`, `limit` | | One page of keys and values, at most 200. Follow `next` |
| `set_lobby_data` | `uid`, `key`, `value`, optional `scope`, `channel`, `user`, `lobby`, `ttl` | | Writes one value within the plan's limits. Covered by `mcp:catalog.write` |
| `delete_lobby_data` | `uid`, `key`, `confirm`, optional `scope`, `channel`, `user`, `lobby` | `mcp:catalog.write` or `mcp:write` | Delete one lobby data key in the selected scope. Ask the caller first, then set `confirm` to true. Deletion also requires the game owner's approval. Requires `mcp:catalog.write` or `mcp:write`. |
| `reset_lobby_data` | `uid`, `scope`, optional `channel`, `user`, `lobby`, `prefix`, `dry_run`, `confirm` | | Deletes many keys. A dry run counts and changes nothing. A real reset needs `confirm` and waits for the owner's approval. Covered by `mcp:catalog.write` |
| `get_lobby_config` | `uid` | | List the lobby settings for each channel and whether each is public. |
| `set_lobby_config` | `uid`, `name`, optional `channel`, `value`, `public`, `delete`, `confirm` | `mcp:catalog.write` or `mcp:write` | Set or delete one lobby remote config value for a channel or every channel. Covered by `mcp:catalog.write`. To delete a value, ask the caller first and then set `delete` and `confirm` to true. Deletion also requires the game owner's approval. |
| `list_lobby_secrets` | `uid` | `mcp:read`, `mcp:keys.manage` or `mcp:write` | List secret names for each channel. Values stay private. |
| `set_lobby_secret` | `uid`, `name`, optional `channel`, `value`, `delete` | `mcp:keys.manage` or `mcp:write` | Store, replace or delete one write-only lobby secret. Every change requires the game owner's approval. Lobby scripts read the secret with secrets.get. No tool returns its value. Requires `mcp:keys.manage` or `mcp:write`. |
| `get_lobby_usage` | `uid` | | Lobby data against the plan, with the plan's lobby limits |
| `get_lobby_analytics` | `uid` | | Lobbies opened and closed, peaks, joins, requests turned away at a plan cap, lobby data use and TURN use over the plan's history window |
| `get_lobby_audit` | `uid`, optional `limit`, `before` | | Every change to lobby data with who made it, newest first. Follow `next_before` for older entries. Secret values are never recorded |

## Field values

- `visibility`: `draft` (owner and admins), `owner` (also owner and admins), `invisible` (link only), or `public`
- `asset_type`: `game`, `application`, `tool`, `mod`, `plugin`, `game_asset`, `dev_asset`, `rom`, `screensaver`, or `live_wallpaper`
- `adult`: marks 18+ content (sexual content or nudity); hidden from search, recommendations and search engines
- `indexable`: `false` keeps the store page out of search engines and AI crawlers
- `build_id`: the build UID (for example `004e044e-...`), not a version string

## Errors

Tool errors come back as `API <status>: <body>`. Common bodies:

| Code | Meaning |
|------|---------|
| `4010` | Not authenticated |
| `4030` | Not allowed: the game isn't yours, or a project token called an account-level tool or another game. Reconnect with **Account** |
| `4031` | Token is read-only |
| `4034` | Buying moved to the player server, or only the project owner can manage admins |
| `4040` | Not found (the message says what) |
| `4090` | Already done: the game is already owned, or the crash has no such file to download |
| `4091` | You can't buy your own game |
| `4092` | The game is free |
| `4093` | The game doesn't accept donations |
| `4006` | Build not found |
| `4096` | Email not verified; use `request_email_code` and `verify_email` |
| `4085` | Not an IANA timezone name |
| `4020` | Not enough balance; top up first |
| `4221` | No billing address for tax; top up by card once or buy on the website |
| `4023` | Buy the game before downloading it |
| `4094` | Total changed since the quote; confirm again with the human |
| `4099` | File still being scanned |
| `4212` | This token can't make purchases |
| `4214` | Waiting for the human's approval (a normal result, not an error) |
| `4215` | The human denied the request |
| `4216` | Wrong or expired approval code |
| `4083` | Website only (account settings, approval links, key management). It does not apply to `set_anonymous_downloads` |
| `4109` | Anonymous downloads were turned on without `confirm_no_license` |
| `4113` | Anonymous downloads are only available on a free listing |
| `4114` | A price or an edition was set while anonymous downloads are on |
| `4071` | Taxonomy value not allowed |
| `4072` | Similar title isn't a public game, or is this game |
| `4225` | Listing check failed, so the page can't go public. Run `validate_listing` |
| `4073` | The token's scopes don't cover this tool; reconnect with a wider preset |
| `4074` | File isn't on a channel this account can see |
| `4075` | Nothing to roll back to |
| `4226` | Invalid channel name or expiry |
| `4155` | Invalid edition |
| `4156` | The game already has 8 editions |
| `4164` | The price comes from the editions; change them with `upsert_sku` |
| `4105` | Developer mode is off. The error lists `mcp_next_steps`: accept `developer-terms` with `accept_agreement` and call `enable_developer_mode` when the person delegated the account. Otherwise the human turns it on at blazium.games/settings |
| `4233` | Invalid parent |
| `4234` | Invalid mod settings |
| `4235` | Invalid press kit |
| `4238` | Invalid store link: wrong site, not https, or a store listed twice |

## Anticheat

These tools need `mcp:anticheat`. `mcp:read`, `mcp:write`, and **Full access** do not include them. They are not on the player server. Reports, keys, and settings stay closed until staff record a signed NDA and a signed contract for that game. `request_anticheat` is the exception: the owner uses it to start that request. Do not describe how a check decides. Profiles are `generic`, `platformer`, and `fps`. Public description: [Anticheat](https://docs.blazium.games/docs/anticheat).

| Tool | Inputs | Access | What it does |
|------|--------|--------|--------------|
| `request_anticheat` | `uid`, contact email, `confirm` | `mcp:anticheat` | Owner only. `confirm` must be true. Staff write to that email |
| `get_anticheat` | `uid` | `mcp:anticheat` | Request status, then the profile and its settings after access is granted |
| `update_anticheat` | `uid`, `profile`, settings for that profile | `mcp:anticheat` | Rejects a setting from the other profile. Shutting admins out is owner-only |
| `list_anticheat_keys` | `uid` | `mcp:anticheat` | The server key ID, name, prefix and revocation time. The secret stays hidden |
| `create_anticheat_key` | `uid`, name, `confirm` | `mcp:anticheat` | `confirm` must be true. Secret once, for the dedicated server only |
| `rotate_anticheat_key` | `uid`, key id, `confirm` | `mcp:anticheat` | `confirm` must be true. New secret once |
| `revoke_anticheat_key` | `uid`, key id, `confirm` | `mcp:anticheat` | `confirm` must be true |
| `list_anticheat_events` | `uid`, optional origin | `mcp:anticheat` | Reports. Origin is the client or a server key's name |
| `list_anticheat_bans` | `uid` | `mcp:anticheat` | Bans for that game |
| `ban_anticheat_player` | `uid`, `player_id`, optional `reason` | `mcp:anticheat` | Ban until explicitly lifted. Timed bans are unsupported |
| `unban_anticheat_player` | `uid`, `player_id` | `mcp:anticheat` | Lift that ban |
| `list_anticheat_mutes` | `uid` | `mcp:anticheat` | Mutes for that game |
| `mute_anticheat_player` | `uid`, `player_id`, optional `reason` and `minutes` | `mcp:anticheat` | Mute for 1 to 525600 whole minutes. Omit `minutes` or use zero to mute indefinitely |
| `unmute_anticheat_player` | `uid`, `player_id` | `mcp:anticheat` | Lift that mute |
| `list_anticheat_notes` | `uid` | `mcp:anticheat` | Notes the game's developers kept |
| `add_anticheat_note` | `uid`, `body`, optional `player_id` | `mcp:anticheat` | Add a note of up to 4000 bytes |
| `enqueue_anticheat_action` | `uid`, `key_id`, `action`, `confirm`, optional `player_id` | `mcp:anticheat` | Choose a current numeric `keys[].id` from `list_anticheat_keys` for this game. Use the exact action name, such as `Warn`. Set `confirm` to true only when the user has confirmed. |
| `list_anticheat_audit` | `uid` | `mcp:anticheat` | Who changed settings, keys, or actions |

## More tools

These tools are listed with the descriptions the live server publishes. Inputs are in each tool's schema, which your client reads when it connects.

### Account, sign-in and privacy

| Tool | What it does |
|------|--------------|
| `open_account_finish` | Returns the website page where the human finishes account setup, accepts changed terms, and sets up, replaces, or turns off an authenticator. An agent never sets up, replaces or turns off an authenticator. Terms, setup and the authenticator skip go through `accept_agreement`, `finish_account_setup`, `continue_account_setup` and `skip_authenticator` only when the human delegated them. |
| `open_password_settings` | Returns the website page where the human changes the password. Never ask the human for the new password in the chat. |
| `start_email_change` | Email a confirmation code for a new address. The human enters that code on the website. This tool does not confirm the change. |
| `sign_out` | Sign this connection out and end the key made for its sign-in. A saved key stays valid. |
| `sign_out_everywhere` | Sign every session of this account out. Agent keys are not listed here; revoke those separately. |
| `list_connections` | Sign-in accounts linked to this user. Passwords and access tokens are not returned. |
| `start_connection` | Start linking GitHub, Discord, X, or Steam. Give the returned URL to the human. The human finishes it in the browser. |
| `unlink_connection` | Unlink a sign-in account. Keep a password or another link so the account can still sign in. |
| `set_profile_visibility` | Who can see this account's profile: public, private, or hidden. |
| `set_presence_sharing` | Turn activity sharing on or off. Friends stop seeing live play when it is off. |
| `get_game_display_name` | The display name this account uses inside one game. |
| `set_game_display_name` | Set the display name this account uses inside one game. |
| `unfriend` | Remove a friend, or cancel an outgoing request, by username. |
| `list_mcp_activity` | List the tool calls this account's agents made over MCP, newest first: tool, outcome, error code, duration, `request_id`, client, and arguments with secrets removed. Results are not stored. Kept 30 days. Filters: `game`, `tool`, `status`, `request_id`, `since`, `until`, `limit`, `cursor`. |
| `export_account` | Download this account's portable copy: profile, purchases, licenses, wallet ledger, cash-outs, reviews, friendships, agent key prefixes, patron memberships, your MCP call log, and the API requests your agents made. Secrets are not included. |

### Standing choices

| Tool | What it does |
|------|--------------|
| `list_standing_choices` | Lists every standing allow or deny for this account, with its key, action, and game. Spend limit and developer mode stay on the website. |
| `set_standing_choice` | Stores an allow or a deny for one action on this agent. Always-ask actions (cash-out, payout address, key changes, add admin, delete game, project sign-in apps) cannot be stored as allow. Always no wins. See [Approvals](https://docs.blazium.games/docs/mcp/approvals). |
| `revoke_standing_choice` | Removes one standing choice by `uid`. |

### Wallet, purchases and patrons

| Tool | What it does |
|------|--------------|
| `buy_post` | Buy one patron post. Requires confirm_total_cents (the post price plus the 8% + $0.25 service fee and tax) and a unique idempotency_key. Past the spending limit it returns approval_required. |
| `pledge` | Join a developer's patron tier from the wallet or by card. Past this agent's spending limit it returns approval_required. idempotency_key is required. |
| `cancel_membership` | Stop renewing a patron membership. Access lasts until the period already paid for ends. |
| `cancel_cash_out` | Cancel a cash-out that has not been sent and return it to the available balance. Waits for the account owner's approval. |
| `set_payout_currency` | Website only: refused with `4083` over MCP. |
| `request_refund` | Ask for a refund of one purchase (`purchase_uid`). Not listed on an account unless Blazium staff turned on MCP refunds for it. On every other account a refund is a human action on the Library page and the route answers `4084`. When it is on, the account owner approves each request. |
| `get_refund_request` | Where a refund stands: the purchase, its refund window and the staff request. Same listing rule and `4084` as `request_refund`. |
| `list_spare_copies` | Spare copies this account can send or redeem. |
| `send_spare_copy` | Give a spare copy to another account. Waits for the account owner's approval. |
| `redeem_spare_copy` | Redeem a spare copy onto this account. |
| `get_my_inventory` | Items in this account's inventory. |
| `list_market` | Public item market for a game. |

### Reports and comments

| Tool | What it does |
|------|--------------|
| `report_cheater` | Send a cheater report for a game this account plays. The report is filed as the signed-in player. |
| `report_game` | Report a game page. owner is the page's account username or uid. |
| `report_player` | Report a player profile. The signed-in account is the reporter. |
| `list_my_bug_reports` | Bug reports this account filed. |
| `list_article_comments` | Comments on a blog article. |
| `write_article_comment` | Comment on a blog article. kind is suggestion, critique, question, or praise. |
| `delete_article_comment` | Delete one of this account's article comments. |

### Updates, changelogs and the asset library

| Tool | What it does |
|------|--------------|
| `check_update` | Builds this account should have for a game, on the channel they follow. Compare file_uid and checksum with what is installed. |
| `get_patch_notices` | Patch notices this account has not acknowledged for a game. |
| `ack_patch_notices` | Mark patch notices as seen. |
| `list_changelog` | Public changelog for a game. owner is the developer's username or uid. |
| `list_asset_library` | Search the public asset library the editor uses. |
| `get_asset_library_item` | One asset-library item, including its download when the caller may have it. |

### Game settings and imports

| Tool | What it does |
|------|--------------|
| `open_web_player_poster` | Poster images are uploaded on the website, not through MCP. Returns the page where the human uploads one. |
| `delete_web_player_poster` | Pass `uid` and `confirm`. Remove the browser-player poster from a game. Ask the caller first, then set `confirm` to true. Removal also requires the game owner's approval. Requires `mcp:build.write` or `mcp:write`. |
| `get_sign_in_providers` | Which providers a game accepts for player sign-in. |
| `set_sign_in_providers` | Replace the providers a game accepts for player sign-in: github, x, discord, steam, email. Also sets the web origins and return URIs that players outside the launcher may use. Send only the lists to change. Waits for the account owner's approval. |
| `get_sign_in_funnel` | How many player sign-ins were opened, needed a step on the website, and finished for a game, per day and per sign-in method. Counts only, for the last days (1 to 90, default 30). |

### Admin invites and key revocation

| Tool | What it does |
|------|--------------|
| `accept_invite` | Accept a game admin invite. This asks the account owner first. Turning on developer mode still finishes on the website. |
| `decline_invite` | Decline a game admin invite, or withdraw one you sent. |
| `revoke_gift_link` | Revoke a gift link that has not been redeemed. Waits for the account owner's approval. |
| `revoke_key_code` | Revoke one unused key code. A redeemed code keeps its license. Waits for the account owner's approval. |
| `revoke_key_pool` | Revoke unused codes in a pool, or one campaign. Redeemed codes keep their licenses. Waits for the account owner's approval. |

### Copyright notices

| Tool | What it does |
|------|--------------|
| `file_dmca_claim` | Files a copyright (DMCA) claim. The filing fee is not refundable. Asks the account owner first, and payment finishes on the checkout page the response returns. |
| `file_counter_notice` | Records a written statement on an open copyright notice that names this account, and emails it to the claimant. It does not restore content or start a waiting period. |
