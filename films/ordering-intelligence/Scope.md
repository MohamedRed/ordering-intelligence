# Together

A group chat becomes one kitchen ticket. Mia and Sam order the same pizza, but only Sam wants extra basil. They can pay individually while the restaurant receives the order once.

## What the film shows

| Time | Story |
| --- | --- |
| 0–4 s | Mia asks about pizza. Two Margheritas appear. |
| 4–12 s | Mia finds Otto on Discord using `/liive Otto`, starts a split-payment group and shares a join link via WhatsApp. Sam joins. |
| 12–16 s | A three-phone montage shows Snapchat, Discord and Telegram as different ways into ordering. It does not depict the same message being broadcast between them. |
| 16–23 s | The cart keeps the classic and extra-basil orders attached to Mia and Sam. |
| 23–30 s | Two €12 pizzas and a €3 delivery fee, €13.50 each. Both payments contribute to ticket #042. The extra basil stays on Sam’s line. |
| 30–50 s | The cook adds the garnish. Another customer collects #043, while the courier takes #042 to its shared destination. |

## Channels and evidence

The concept illustrates project designs. The review was based on repository code and plans. There was no live provider testing. Paths below are relative to the full application repository at revision `61c049b6`.

| Channel | Evidence and limits |
| --- | --- |
| Discord | Restaurant search by slash command and group-start selection in `backend/services/channel-gateway/cmd/channel-gateway/discord_interactions_commands.go` and `discord_interactions_selection.go`. |
| Snapchat | Lens session, store selection, cart and voice-turn endpoints documented in `docs/omni_channel_agent.md`. The film illustrates the Lens cart. |
| Telegram | Bot, inline group-order action and mini app. See `telegram_inline_helpers.go` in the channel gateway and `apps/telegram-mini`. |
| WhatsApp | Group invitation sharing via a prefilled message in `apps/consumer/lib/platform/mobile_share_links.dart`. Inbound ordering is also in the plan. The film only shows the invite. |
| TikTok | Sign-in via the mobile OAuth flow. The channel plan proposes a link to web chat, with native messaging contingent on access. |
| Instagram | The channel plan proposes Meta messaging via webhooks. The review did not establish an active ordering integration. |

The mobile share sheet also has SMS, system sharing and conditional Messenger support. The product plans are `.cursor/plans/omni-channel_agent_5524531c.plan.md` and `.cursor/plans/omni+grouporders_6f892c8d.plan.md`.

## Group checkout

The shared UI offers one payer or split payment in `apps/shared/consumer_ui/lib/mini_app/widgets/group_order_panel_create.dart`. Group creation, invite acceptance, items, locking and checkout are handled in the channel gateway and order service. See `backend/services/payments-service/src/handlers/checkout_helpers.ts` for payer selection.

The example uses identical pizza prices, a free modifier, no tip and a single address. Allocating the delivery fee in proportion to item subtotal gives €1.50 per person here. Different baskets can produce different shares.

The companion film Extra Basil covers voice ordering, paper menu capture and location-specific prices. Together uses those seconds for the social invitation and group checkout. The broader project also covers operational tooling, staff intervention, driver dispatch and customer notifications.
