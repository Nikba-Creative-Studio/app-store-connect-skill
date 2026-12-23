# Screenshots and previews

## Choose the right asset

A screenshot demonstrates actual use. A preview demonstrates motion through screen recording. A campaign illustration or product page header has a different placement and specification. Check [Asset Best Practices](https://developer.apple.com/app-store/asset-best-practices/) and [asset management](https://developer.apple.com/help/app-store-connect/manage-app-information/manage-your-app-store-assets/) for the requested placement.

## Plan and capture

1. Inventory real screens and meaningful states. Use the opening one to three images to explain the value even if a visitor never swipes. Without a preview, search may show these depending on orientation. Give each subsequent image a distinct job. This is an editorial strategy, not a minimum count.
2. For each shot record order, locale, device, screen path, seeded fictional data, action, visible proof, optional headline and paid access. Example for a Romanian itinerary app:

| File | Capture state | Optional overlay |
| --- | --- | --- |
| 01-plan.png | Open a populated three-day trip with dates and stops | Vezi excursia pe zile |
| 02-move.png | Select one stop and open the day picker | Mută o oprire pe mâine |
| 03-share.png | Open the in-app link sharing view with test data | Trimite planul prietenilor |

3. Use the target build on device or simulator. Set language, region, appearance and permissions. Seed realistic demo content. Wait for loading, remove debug banners, notifications and personal information. On macOS, identify the correct simulator with `xcrun simctl list devices booted`. After navigating, run `xcrun simctl io "$UDID" screenshot 01-plan.png` with its actual identifier and a fresh destination. For recurring sets use UI tests with stable fixtures and wait for the target element.
4. Keep originals. Use real UI at native proportions. If inputs are missing, provide a shot list or labeled mockup and identify missing captures. Never present fabricated UI as shipping screens. Adapt composition for iPad split views, desktop windows and landscape. Avoid stretching a phone layout across platforms.
5. Keep the main proof large and clear at thumbnail size. Use consistent margins and typography, strong contrast and a short localized headline only when it adds meaning. Leave space around critical controls. Inspect full resolution and a reduced contact sheet in order. Fix clipping, repeated states, stale UI and mismatched locales.

## Review and export

[Review Guidelines 2.3](https://developer.apple.com/app-store/review/guidelines/#accurate-metadata) cover actual use, paid content, accuracy, age suitability and rights. Avoid sets consisting only of login, splash or title art. Clearly identify purchases needed for highlighted content. Use licensed material and fictional accounts. Keep assets suitable for 4+ even for mature apps. Follow Apple's asset guidance on avoiding prices, discounts, URLs, copyright symbols, other stores, Apple accolades and unsupported claims.

Read the live [screenshot table](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/) before export. Build a matrix of platform × locale × slot × orientation with exact pixel pairs and required, scaled or custom status. Check SDK-specific effective dates. Use 1–10 JPEG or PNG files per provided size, without transparency or alpha. Scaling is useful only when UI remains representative.

Portrait examples from the December 2026 table, in pixels. Verify landscape separately.

| Slot | Example accepted dimensions |
| --- | --- |
| iPhone Dynamic Island medium | 1179×2556, 1206×2622 |
| iPhone Dynamic Island large | 1260×2736, 1290×2796, 1320×2868 |
| iPhone Face ID large | 1242×2688, 1284×2778 |
| iPad 13-inch | 2064×2752, 2048×2732 |

The summary names medium Dynamic Island for iPhone and 13-inch for supported iPad. The detailed rows also describe large-display fallback and conditional requirements. Check the target version's actual slots before declaring coverage. Where uncertain prepare medium and large iPhone sets. Check Duo, Watch, Mac, TV, Vision Pro and extensions separately. Never infer acceptance from one passing image.

## Video

Check [preview specs](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) for current resolutions, codecs, audio, frame rate and orientation. For supported platforms, previews are optional, up to three per device size and language, 15–30 seconds each. Use in-app screen recordings per 2.3.4, observing extension exceptions. Start with the action, make the story understandable muted, use explanatory overlays sparingly and select a representative poster. Inspect playback, rights and localized text separately from screenshot validation.
