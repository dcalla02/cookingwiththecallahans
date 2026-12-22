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

## Linking recipes

In any recipe field, `[Thai Peanut Sauce](/recipes/thai-peanut-sauce/)` links to another recipe.
The address is the recipe's file name without `.json`. Additions to a recipe that has a chart
go in its notes (e.g. "Dan's way") so the chart keeps matching the ingredient list.

## Domain

- DNS is at GoDaddy: four A records for `@` (185.199.108.153, .109, .110, .111) and a CNAME `www` -> `dcalla02.github.io`.
- Repo Settings -> Pages: custom domain `cookingwiththecallahans.com` (www forwards to it), Enforce HTTPS on.
  GitHub issues and renews the certificate (covers both addresses) automatically.
- Don't change or re-save the custom domain unless DNS changes. Every change restarts GitHub's
  certificate request, which once sat stuck for 15+ hours (Dec 2026) and left the site showing
  browser warnings. If that happens, opening Settings -> Pages in the browser seemed to get it moving.
