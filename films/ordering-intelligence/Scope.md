# Origins

The opening call and the group delivery meet at the same restaurant. The shared order keeps one small detail intact from checkout to the box. Sam gets extra basil.

## The 50-second edit

| Time | Story |
| --- | --- |
| 0–8 s | Music and kinetic type introduce Jo. An on-screen transcript turns the call for a Margherita into pickup ticket #043. |
| 8–13 s | A cutaway shows how Otto builds the menu. A scan picks up four pizzas, their ingredients and their prices. The restaurant reviews the menu and publishes it. |
| 13–17 s | Three separate storefronts appear on Snapchat, Discord and Telegram. |
| 17–24.5 s | Mia starts a group order in Discord. She shares a WhatsApp invite with Sam, who joins her cart. |
| 24.5–31 s | Two €12 pizzas and €3 for delivery. Each guest pays €13.50. |
| 31–35 s | The kitchen sees the group ticket #042, the phone pickup #043 and an app ticket #044 in one queue. |
| 35–44 s | Staff prepare #043 for collection and assign a courier to #042. The map updates until delivery at 19:42. |
| 44–50 s | The printed labels pair Mia with Discord and Sam with WhatsApp. Both cartons belong to order #042. The product and studio names close the film. |

The voice ordering flow follows `docs/ai-ordering-platform-spec.md`. The printed menu sequence condenses the extraction and review steps in `docs/menu-ingestion-ocr.md`. The film makes no processing time or recognition accuracy claim. Location-specific price setup from the first edit is omitted to leave time for the split checkout.

## Channels and evidence

The platform marks identify how each guest entered the group order. The delivery labels are a visual storytelling choice for this concept. They do not imply that the restaurant prints social information in production. The review was based on repository code and plans. There was no live provider testing. Paths below are relative to the full application repository at revision `61c049b6`.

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
