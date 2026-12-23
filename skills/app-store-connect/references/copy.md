# Product page copy

Start from one audience, the task they want to finish and an observable result. Map each claim to a screen, release note or confirmed fact. If a feature is paid, label the purchase requirement wherever featured. Leave unconfirmed claims out of paste-ready text.

## Common iOS field map

Use a flat UTF-8 JSON object for the checker. Set `release` to `first` or `update`. For partial edits, deliver only requested fields and count them directly. The checker expects a full core record.

| Key | Scope and limit | Writing decision |
| --- | --- | --- |
| name | Shared, 2–30 characters | Use a distinctive, searchable name. Preserve brand spelling. |
| subtitle | Shared, optional, 30 characters | Add the main use case or advantage. Read beside the name. |
| privacy_url | Shared, required for iOS | Verify a public policy matching this app and locale. |
| promotional_text | Optional, 170 characters | Highlight a timely capability. Can change between versions. Set a reminder in the handoff to retire stale copy. |
| description | Version, required, 4,000 characters | Lead with the result. Follow with a short workflow, concrete benefits and purchase details. Use plain text with line breaks. |
| keywords | Version, required, 100 bytes | Use comma-separated search terms, each longer than two characters. |
| support_url | Version, required | Include protocol and open the page to check real contact information. |
| marketing_url | Version, optional | Link to the relevant product page. |
| whats_new | Updates only, required then, 4,000 characters | Explain what changed, where to find it and the effect. Omit for first release. |
| review_notes | Private, optional, 4,000 bytes | Supply testing steps separately from customer-facing content. Exclude secrets. |

Check [shared fields](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/) and [version fields](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/). The [search guide](https://developer.apple.com/app-store/search/) describes 100 characters. Follow the stricter version reference and measure the exact UTF-8 payload including commas. For example, `hartă` takes six bytes. The checker counts Unicode code points for character fields. Confirm complex emoji and combining marks in the live editor.

## Editorial pass

- Build a short pool of local queries around tasks, objects and outcomes. Remove duplicate words, redundant plurals, filler, company, name, subtitle and category terms, unrelated trends, other apps and unauthorized marks. Join with commas without padding. Preserve spaces within phrases. Label hypothetical search demand unless measured.
- For a trip planner, replace “The ultimate travel companion” with “Group stops by day and share your route with friends” only if both actions exist. Pair the sentence with the itinerary screen. Use [Apple’s product page guidance](https://developer.apple.com/app-store/product-page/) for the opening and feature order.
- Choose the primary category by core function and user expectation. Recommend a secondary category only when genuinely relevant. Check the actual category list in the editor.
- For each locale, adapt terms, dates, units, examples and CTA wording to local usage. Match labels to the localized UI. Check reading direction and text expansion on exported images. Keep the product name stable unless a localized brand is approved.
- [Adding a localization](https://developer.apple.com/help/app-store-connect/manage-app-information/localize-app-information/) may inherit primary-language assets and values. Supply fresh descriptions and keywords, inspect inherited fields on each platform and distinguish listing language from in-app language support. Check approval and screenshot prerequisites before changing the primary language.
- Return clean copy by field with counts outside the pasted text. Keep unresolved URLs, legal claims and account decisions in a separate list.
