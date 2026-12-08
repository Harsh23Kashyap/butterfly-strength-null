# website

Static site (Vite, TypeScript). From this folder: `npm ci`, `npm run build` (projects results into public/data.json, writes dist/), `npm run check` (projection check), `npm run preview` (127.0.0.1). Set `SITE_BASE` to the served path before building; the default is `./`. `python3 tools/check_export.py <export.json>` checks an exported evidence file against the site data and claims.json.
