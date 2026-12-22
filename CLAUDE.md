# Ric Erickson's bonsai and art site

Quarto website, published to https://ricericksonbonsai.github.io by GitHub Actions on every push to `main`.

- Pieces live in `data/*.yml`. Adding or changing a piece means editing that file, never the page or template.
- Photos: put originals in `photos-inbox/<bonsai|art|for-sale|home>/`, run `.venv/bin/python scripts/prepare_photos.py <name>`, then use the new `images/<name>/*.jpg` path. Never copy an original into `images/`: it may contain the GPS location of Ric's home.
- Never write or guess descriptions, species, ages, sizes or prices. Leave `PLACEHOLDER` and ask Steffen.
- Sale status is `available`, `reserved` or `sold`. The price and button disappear by themselves when it is not `available`.
- In templates, photos must stay Markdown images (`![](...)`). As raw HTML, Quarto does not load the click-to-enlarge code.
- Before committing: `quarto render`, then `.venv/bin/python scripts/check_site.py`.
- Pushing to `main` makes changes public. Ask Steffen first.
