---
name: app-store-connect
description: Prepare, localize and audit Apple App Store Connect product pages, ASO metadata, screenshot sets, app previews, release notes and App Review handoffs. Use for store listing work, including Romanian requests for capturi de ecran, descrieri and cuvinte-cheie. Skip unrelated signing, CI and build debugging.
---

# App Store Connect

Respond in the user's language. Write each storefront deliverable in its requested locale.

1. Identify the target app, version, platforms, locales and task from the brief, project, supplied assets or authorized account. Check release changes, UI strings, device support and purchase gates against the shipping build. Separate observed behavior from proposals. Ask only for gaps that change the result. Continue with independent drafts.
2. Read the matching guide and follow its Apple links for current requirements. Check the applicable platform, effective date, SDK and live field constraints. Cite the specific section for blockers. Distinguish Apple rules, editorial suggestions and unresolved facts. If offline, identify which checks remain provisional.
   - [Copy and localization](references/copy.md) for metadata, search and release text.
   - [Screenshots and previews](references/media.md) for capture plans, production and visual QA.
   - [Submission and experiments](references/review.md) for privacy, review access, release readiness and conversion testing.
3. Deliver the requested artifact. For an audit, locate each issue by field or filename, give the evidence and a concrete fix, and prioritize submission blockers. For production, save editable sources and requested exports when possible. Keep private review details separate from public copy. Report only checks actually run.
4. Run relevant local checks from this skill directory. Use one JSON file per locale and one image directory per locale and display slot. Rerun after fixes.

```sh
python3 scripts/check.py metadata /path/to/locale.json
python3 scripts/check.py screens /path/to/set --size 1206x2622 --size 1179x2556
```

Supply only sizes confirmed for that slot and orientation. Screens require Pillow. The checker covers common iOS listing fields and file properties. Account state, visual accuracy, rights and final validation need separate review.

Drafting does not authorize account changes. For requested live work, confirm the app identifier, locale, version and intended operation from context, preserve existing unrelated values, use authorized access and verify saved state. Treat saving, submitting and releasing as separate actions. If a write times out, read back before retrying. Never put keys or passwords into deliverables.
