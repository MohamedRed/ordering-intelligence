# Duet

Otto publishes one menu. Jo orders by phone, while Mia and Sam use a group chat. The kitchen sees both orders and keeps the extra basil on Sam’s pizza.

## The 50-second edit

| Time | Story |
| --- | --- |
| 0–5.5 s | The printed menu enters over the final shot of pizza preparation. “One menu.” becomes “Scan the menu.” Otto scans four pizzas, checks their prices and publishes them. |
| 5.5–12.5 s | “Order by phone.” leads into Jo’s AI call. The transcript confirms a Margherita for pickup, order #043. |
| 12.5–16.5 s | “Or in chat.” opens into storefronts on Snapchat, Discord and Telegram. |
| 16.5–25.5 s | “Ordering together?” introduces Mia and Sam. Mia starts the order on Discord and shares the link through WhatsApp. |
| 25.5–31.5 s | “One shared cart.” leads to split payment. The €27 cart opens two individual checkouts on Mia’s and Sam’s phones. Each pays €13.50 for a €12 pizza and half the €3 delivery fee. |
| 31.5–35 s | The chef slides a pizza into the oven as two payments become one kitchen ticket. The screen shows group order #042, phone pickup #043 and app order #044. |
| 35–41 s | “Pickup or delivery?” opens into Jo’s pickup and Mia and Sam’s courier assignment. |
| 41–45 s | The interface moves from dispatch to a route over night traffic. The route ends at 19:42. |
| 45–50 s | Both boxes carry #042. The labels pair Mia with Discord and Sam with WhatsApp. The product and studio names close the film. |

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
