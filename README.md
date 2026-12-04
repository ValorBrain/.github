# ValorBrain/.github

The public profile of [github.com/ValorBrain](https://github.com/ValorBrain).

- `profile/README.md`: the page GitHub shows on the organization's front page.
- `profile/banner-light.svg` and `profile/banner-dark.svg`: the header, picked by the reader's color scheme.
- `scripts/banner.py`: regenerates both banners.

## Regenerating the banners

Every piece of text in the banners is converted to outlines, because GitHub renders the README images in a sandbox where web fonts never load. The script needs the brand kit's logo and fonts (Hanken Grotesk and JetBrains Mono, both under the SIL Open Font License):

```bash
python3 -m venv .venv && .venv/bin/pip install fonttools brotli uharfbuzz
.venv/bin/python scripts/banner.py <brand-kit-dir> profile/
```

`<brand-kit-dir>` holds `valorbrain-logo-horizontal-light.svg`, `hanken-grotesk-latin-wght-normal.woff2` and `jetbrains-mono-latin-wght-normal.woff2`. The colors are the brand tokens v2.1, set at the top of the script. The script prints the width of the text columns, so a longer headline that would run into the terminal card shows up before you commit.
