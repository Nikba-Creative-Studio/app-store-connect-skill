# App Store Connect Skill

Free, MIT-licensed skill for Codex and compatible agents. Turn a build, a product brief or a folder of screenshots into a localized App Store listing and a concrete review checklist.

- [Write product copy](skills/app-store-connect/references/copy.md) with field limits, keyword byte counts and release-specific notes.
- [Plan screenshots](skills/app-store-connect/references/media.md) around real app states, capture them in Simulator and inspect exported sets.
- [Prepare for review](skills/app-store-connect/references/review.md) with privacy questions, reviewer paths and a conversion experiment.

## Install in Codex

Clone into a new directory and copy the self-contained skill. If you already have a skill named `app-store-connect`, compare the folders before replacing it.

```sh
git clone https://github.com/Nikba-Creative-Studio/app-store-connect-skill.git
cd app-store-connect-skill
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
test ! -e "$dest/app-store-connect" && cp -R skills/app-store-connect "$dest/"
```

Restart Codex and try one of these prompts.

> Use $app-store-connect to inspect the release changes and write en-US metadata for our first iOS release. Flag anything you cannot verify.

> Folosește $app-store-connect pentru a pregăti pagina în română. Propune ordinea capturilor pentru iPhone și iPad, scrie textele de pe imagini și verifică fișierele exportate.

## Run the offline checker

Use Python 3.9+ from the repository root. [The Romanian example](examples/ro.json) describes a fictional app. Replace the example URLs with real public pages. The metadata command uses only the standard library.

```sh
python3 skills/app-store-connect/scripts/check.py metadata examples/ro.json
```

For images and tests, install Pillow in a virtual environment. Put only the images for one locale and display slot in each folder. Substitute the path and allowed sizes from [Apple's current table](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/).

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install Pillow
python3 -m unittest discover -s tests -v
python3 skills/app-store-connect/scripts/check.py screens ./shots/ro/iphone-medium --size 1179x2556 --size 1206x2622
```

Exit codes are 0 for local success, 1 for findings and 2 for usage or input errors. The checker reads local files, performs basic URL syntax checks and never uploads anything. It cannot verify live links, visual claims, account requirements or App Review acceptance.

## Scope and sources

The guides focus on App Store product pages and iOS/iPadOS examples. Follow the linked Apple sources for other platforms and changing requirements. The skill includes no account client or credentials. Live edits require separate authorized access.

Start with [Apple’s asset best practices](https://developer.apple.com/app-store/asset-best-practices/), [product page guidance](https://developer.apple.com/app-store/product-page/) and [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/). Contributions that change a rule should cite the relevant Apple section and add a boundary test where applicable.

Independent project by Nikba Creative Studio. No Apple affiliation. The [MIT license](LICENSE) covers the original project files. Apple documentation and third-party assets retain their respective rights.
