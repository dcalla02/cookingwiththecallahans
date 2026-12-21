# Cooking with the Callahans

Family recipe site. Recipes are JSON files in `content/recipes/`, edited through
[Pages CMS](https://app.pagescms.org) (config in `.pages.yml`). Every push to `main`
runs `node build.mjs` in GitHub Actions and publishes `_site/` to GitHub Pages.

- `content/recipes/*.json` – one file per recipe (title, categories, ingredients, directions, notes, source, photo)
- `content/charts/<recipe>.json` – optional step grid for a recipe; hidden automatically if the
  recipe's ingredient count changes
- `content/tips.json` – the Tips page
- `media/` – uploaded photos
- `tools/` – one-time import of the original Word docs (not needed day to day)

Preview locally: `node build.mjs` then `python -m http.server --directory _site`.
