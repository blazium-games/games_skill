---
name: blazium-games-analytics
description: Read and summarize Blazium Games analytics for one game, including store page views, unique visitors, countries, downloads, browser plays, purchases, sign-ins, registered events, build health and hosted services. Also change remote config settings, and create and read A/B tests. Use when the user asks how their game page is doing, for traffic numbers, for an analytics summary, or to change or test a setting of a live game.
license: MIT
---

# Blazium Games: Analytics

Summarize store page traffic, downloads and plays for one game.

## Invoke This Skill When

- "How is my game page doing?", "how many visitors did I get?"
- "Which countries are my players from?"
- The user runs the `analytics_summary` prompt
- "Change the start gold without a new build", "which version works better?"

## Prerequisites

- The `blazium-games` MCP server is connected (read access is enough)

## 1. Fetch

1. Resolve the game with `list_games` if the user did not give a `uid`.
2. Call `get_game_analytics` with `uid` (or read `blazium-games://games/{uid}/analytics`). Pass `build` only to limit `events[]` to one build. It changes no other number.

In `get_game_analytics` you cannot choose a date range. Each number has the fixed period shown below, so name that period with every number you report. For any other period, a comparison, a split by country or build, or player numbers such as retention, use section 4.

## 2. Periods

- **30 days**: the last 30 days, up to now.
- **Plan history**: as far back as the game's plan keeps data. Free is 45 days, Grow is 1 year and Scale is 5 years. `sapi.since` and `lobby.since` give the exact start. These are not all-time totals.
- **All time**: no limit.

There is no weekly total here. `daily[]` counts store page views, not visitors. For "this week" or for visitors per day, use section 4.

Days are UTC, written `YYYY-MM-DD`. `daily[]`, `downloads.daily[]` and `plays.daily[]` have every day, with 0 for an empty one. Other daily lists leave an empty day out. In a block marked `truncated`, a missing day is unknown, not 0. The lists can be out of order. The first and the last day are not full days.

## 3. Fields

| Field | Period | Meaning |
|-------|--------|---------|
| `last_30_days.views` | 30 days | Store page views, without embedded widgets |
| `last_30_days.unique_visitors` | 30 days | Distinct browser sessions that viewed the page |
| `last_30_days.downloads` | 30 days | Downloads that went through |
| `last_30_days.purchases` | 30 days | Paid purchases and donations |
| `last_30_days.earnings_cents` | 30 days | What the seller earned, in US cents, after refunds |
| `last_30_days.players_active` | 30 days | Library players who played. A person who played two of the games counts once |
| `funnel.visits`, `funnel.downloads`, `funnel.purchases` | 30 days | Page views, downloads from the store page (each signed-in player once, without the team) and purchases without donations. Totals for the same days, not one visitor's steps |
| `funnel.download_rate`, `funnel.purchase_rate` | 30 days | Downloads per view, and purchases per download, as a ratio. The totals are not linked, so it is not a conversion rate and can be above 1. Left out when there is nothing to divide by |
| `sales_visible`, `sales_hidden_reason` | Now | `sales_visible` is false for a team member who is not the owner or a manager, and for a key without `mcp:read` or `mcp:money`. Purchases and earnings are then null, not 0. Tell the person the reason |
| `daily[].day`, `daily[].count` | 30 days | Store page views per day |
| `total_views` | Plan history | Store page views (`visited` actions) |
| `unique_visitors` | Plan history | Distinct browser sessions that viewed the page |
| `country_breakdown.countries[].country`, `country_breakdown.countries[].count`, `country_breakdown.countries[].percent` | Plan history | Sessions per country. `percent` is text, such as `"38.2"`, and leaves out sessions with no known country |
| `actions[].action`, `actions[].count` | Plan history | Page actions by name. The embed action is a view of an embedded widget on another site |
| `per_game[].visitors` | Plan history | Page **views**, not people. It equals `total_views` for one game |
| `per_game[].views_30d`, `per_game[].unique_30d` | 30 days | Page views and distinct sessions |
| `downloads.total`, `downloads.unique_users`, `downloads.anonymous` | 30 days | Downloads that went through, the signed-in accounts among them, and downloads with no account |
| `downloads.by_source[].source` | 30 days | `website`, `asset_library` (Godot or Blazium editor), `api`, `mcp_player`, `mcp_dev` |
| `downloads.by_access[].access` | 30 days | `anonymous`, `owner`, `free`, `purchase`, `grant`, `key`, `bundle`, `membership`, `steam`, `preview` |
| `downloads.by_client[].client`, `downloads.by_country[].country`, `downloads.daily[].count` | 30 days | Downloads by program, by country and by day |
| `downloads.by_outcome[].outcome` | 30 days | Every attempt, including refusals such as `sign_in_required` and `payment_required` |
| `plays.total`, `plays.unique_users`, `plays.anonymous` | 30 days | Plays in the browser player. They are not downloads |
| `plays.total_seconds`, `plays.median_session_seconds` | 30 days | Time in the browser player |
| `plays.by_source[].source`, `plays.by_role[].role`, `plays.daily[].count` | 30 days | Browser plays by place, by `full` or `demo`, and by day |
| `play.players`, `play.play_seconds` | All time | Players and play time recorded in player libraries |
| `play.players_active` | 30 days | Library players who played |
| `connections.sign_ins`, `connections.login_started`, `connections.abandoned`, `connections.by_provider` | Plan history | Player sign-ins finished, started and given up, and finished sign-ins by provider |
| `connections.lobby_admitted`, `connections.lobby_refused`, `connections.lobby_failed` | Plan history | Lobby joins |
| `connections.ice_sessions`, `connections.ice_denied`, `connections.signal_connections` | Plan history | Multiplayer connections. Every number in `connections` also has a 30-day twin, such as `connections.sign_ins_30d` |
| `events[].name`, `events[].count`, `events[].unique_devices`, `events[].daily[].count` | Plan history | Allowed events registered with `set_funnels` (legacy name for allowed events). `complete` is `false` when the numbers could not be worked out. `get_event_results` has the fields and builds. Launch events such as `boot_ok` are never here. For ordered multi-step funnels, call `list_funnels` and `query_funnel` |
| `health.band`, `health.devices`, `health.boot_ok`, `health.crash_on_boot`, `health.median_session_seconds` | 30 days | Launch health of the stable build, counted in devices. It is updated about once an hour while launch events arrive, so a build that nobody launches keeps its last numbers. Left out when the build never had launch events. `get_build_health` has the newest 50 builds, with the time of each update |
| `crashes_7d`, `crashes_internal_7d` | 7 days | Crash reports of players. The second number has those from developers, testers and game servers |
| `reviews.count`, `reviews.enjoyed`, `reviews.quality_avg`, `reviews.unreplied` | All time | Player reviews |
| `sapi.enabled`, `sapi.totals.calls`, `sapi.totals.errors`, `sapi.totals.refused`, `sapi.daily[].calls`, `sapi.logics[].logic` | Plan history | Scripted API use. `get_sapi_analytics` returns the same block |
| `lobby.plan`, `lobby.totals.lobbies_created`, `lobby.totals.peak_players`, `lobby.totals.cap_rejected`, `lobby.daily[].joins` | Plan history | Lobby use, the plan and refusals at its limits. `get_lobby_analytics` returns the same block |

`downloads.truncated` or `plays.truncated` set to `true` means the report reached its row limit. The numbers in that block can be too low, and days can be missing from it. Tell the user. `events[]`, `sapi` and `lobby` have no row limit. When `complete` is `false` in one of them, give the `reason` and do not report its numbers as 0.

`failed_blocks` names each of `events`, `sapi` and `lobby` that could not be loaded. It is empty when all are fine. The numbers of a named block are unknown, even where they read 0. Say that they could not be loaded, and use the other blocks as usual.

Analytics are aggregate. Individual visitors are not identifiable through the MCP.

## 4. Questions about any period

1. Call `list_analytics_metrics` when you do not know the name of a number. Common names are `active_players`, `new_players`, `sessions`, `playtime`, `purchases`, `earnings` and `events`. `earnings` is what the developer gets, in cents.
2. Call `list_analytics_dimensions` with `uid` for the fields that split or filter, and with `name` for the values of one field, such as a build or an event name.
3. Call `query_analytics` with the dates. The end day is the first day that is not counted. Take the step "total" for one number over the whole period.

For "how many players come back", call `query_retention`. Split it by `platform` to compare Windows with Linux. To compare groups of players over time, such as the new players of two builds, call `query_cohorts`. For all games together, call `get_account_analytics`. For "which of my games does best" or "how do my games compare", call `compare_games`: one call has every game with the change since the period before. When a value is `null`, report its `reason`. When a number is missing, `get_analytics_coverage` says which days have numbers.

"New players and day 1 retention by country, December against November" is one call: the metrics `new_players` and `retention_day_1`, the dates 2026-12-01 to 2027-01-01, the step "total", split by `country`, compared with 2026-11-01..2026-12-01.

"Did build 1.3 keep new players better than 1.2?" is one call of `query_cohorts` with `group_by` "first_build". Compare the two rows in the same column, such as day 7, and say how many players each group has. A small difference between small groups can be chance.

For "only players who did X" call `list_player_groups` and send the uid of the group as `segment`, also to `query_funnel` and to `query_analytics_histogram` for playtime and sessions. If no group fits, propose rules and save one with `set_player_group` when the person agrees. A hidden number is not 0. Never work it out from other answers.

Read the answer with care:

- `notes` says what to tell the person. Pass it on.
- An answer has at most 200 rows. When it has `next`, call again with the same arguments and `next` before you add anything up.
- Player numbers, retention, cohort tables and player groups are empty until the daily player numbers of the game are worked out. `get_analytics_coverage` says through which day they are. Say so, and do not read it as no players.
- A value of `null` is not known. It is never 0. With `enough_data` set to `false` there were too few players for a ratio. In a cohort table `state` says it: `too_few_players`, `too_few_active` or `not_happened`. Do not work a hidden number out from other questions.
- With `complete` set to `false` a part is still missing. Report `reason` when it is there.
- With `limited_by_plan` set to `true` the plan shows a shorter period than you asked for. Report the dates in the answer and the first allowed day.
- A player is one install, or one signed-in account when the game sends no install id. The same person on two devices is two players.

## 5. Alerts and the weekly report

`get_analytics_alerts` lists the alerts of a game, which are open now, and the last starts and ends. Read it first when somebody asks what changed.

To add an alert, read the list, add one rule and send the whole list with `set_analytics_alerts`. A rule that you leave out is removed. "Tell me when players drop by a third" is `{"metric": "active_players", "condition": "falls_by", "value": 33}`, against the same weekday a week before. Sales have no alerts.

`set_weekly_report` turns the weekly report on or off. Turn it on only when the person asks for it.

## 6. Remote config and A/B tests

Remote config changes a setting for players who already have the game. The game must read that setting in its code. An A/B test gives players different values at random and compares the versions.

- **Read:** `get_remote_config` has the draft and the live values. `list_experiments` has the tests of a game, and `get_experiment_results` compares the versions of one test.
- **Change:** `set_remote_config` saves a draft, and `publish_remote_config` makes it live for players. `rollback_remote_config` goes back to an earlier version.
- **Test:** `create_experiment` saves a test, and starts it only with `start_now`. `promote_experiment_winner` ends it and makes one version the normal setting for everybody.

Before each change, call the tool with `dry_run: true` and show the preview. Send `confirm: true` only when the person agrees, because publishing, starting a test and choosing a winner reach players.

When you report a result, say how many players each version has and how certain the difference is. While players are missing, say that it is too early to tell, and do not name a winner. If the split is not as planned, look for the cause first.

Only players who agreed to usage events are in a test. A test on prices is refused, and you cannot allow it. Never put a key or a password into a setting: every player can read it.

## 7. Summarize

Report in a few sentences, with the period of each number:

- Views and unique visitors in the last 30 days
- Top three countries with percentages (plan history)
- The funnel: store page downloads and purchases beside views. Do not call the ratios conversion rates
- Downloads by source, and refusals worth fixing (many `payment_required` or `sign_in_required` attempts, for example). The answer does not say where refused attempts came from
- One suggestion, such as improving the tagline if views are high but downloads are low

For setting up, validating, and verifying custom or built-in analytics events end to end, use the `instrument_game` prompt with `check_analytics_setup`, `list_event_schemas`, `upsert_event_schema`, `set_event_references`, `validate_events`, `list_recent_events`, `get_event_refusals`, and the `analytics.first_event` event feed. For virtual currency and item earned/spent/held reports, exploit warnings, and misspelled currency hints, call `get_economy_report` (informational only: never use those figures for payouts). For crash trends, use `blazium-games-debug-crash` instead. For performance numbers or to compare two builds, use `blazium-games-performance`. To be told about each new crash or bug report as it arrives rather than reading totals, subscribe to `crash.created` and `bug.created` (see `blazium-games-crash-reporting`).

## Docs

- https://docs.blazium.games/docs/download-analytics
- https://docs.blazium.games/docs/analytics/remote-config
- https://docs.blazium.games/docs/analytics/ab-tests
- https://docs.blazium.games/docs/mcp/reference
