# Ordering Intelligence in 50 seconds

For the [Liive portfolio](https://liive.studio/work?project=ordering-intelligence), the question is whether the kitchen can get a small detail right when requests arrive from different places. One order gives the audience a detail to watch for.

## Product scope

The [initial platform spec](../../docs/ai-ordering-platform-spec.md) starts with voice ordering for restaurants. It describes the caller, restaurant staff, owner, platform operator and integration engineer. The wider design is visible in the [applications](../../apps/README.md), [multichannel design](../../docs/omni_channel_agent.md), [menu photo pipeline](../../docs/menu-ingestion-ocr.md), [menu lookup](../../docs/menu-grounding.md) and [backend services](../../backend/services). Links here are relative to the full Ordering Intelligence repository.

| Product responsibility | What the audience sees | Wider scope behind the edit |
| --- | --- | --- |
| Guest request, 0–16 s | AI picks up, captures the modifier and hands off to a three-device composition. | Voice, messaging and app sessions share menu and order context. Other surfaces include web, car and conversational ordering. The portfolio also describes kiosks and drive-thru. |
| Menu and location, 16–23 s | A scanned paper menu becomes an editable menu. Nice and Cannes have different prices for the same pizza. | Photo validation, structured extraction, staff review, local availability, modifiers, recommendations and customer context. This sequence is a cutaway showing the source of the price. |
| Payment and kitchen, 23–33 s | A priced receipt becomes a paid ticket beside chat and app orders. The cook sees which pizza gets extra basil. | Order validation, payment state, staff decisions, wait-time logic, alerts, changes, cancellations and escalation. |
| Fulfilment, 33–46 s | The counter handles #043, then a courier takes #042. The customer follows the route. | Pickup, dispatch, driver shifts, assignments and notifications. |
| Result, 46–50 s | Two pizzas, one with the additional garnish. Product and studio names close the film. | Store onboarding, channel setup, voice configuration, operations monitoring and incident handling support the service outside the customer journey. |

The early phase-one specification deferred several channels, direct POS integration, payments and logistics. The film illustrates the broader product direction. It makes no launch, uptime, processing speed or order accuracy claim. No live order, phone call, charge, customer record or dispatch was used.
