# Optional Vercel publishing

Run from the trip folder with an authenticated Vercel CLI. Check that the only shareable file in `public/` is the reviewed `index.html`. Keep exports, screenshots of tickets, personal details and credentials outside it. A preview also uploads the page.

For an existing trip, verify the project in `public/.vercel/project.json`. For a new trip, choose a unique project name under the intended account. Inspect the name before creating it. If it exists, verify ownership and purpose first.

```sh
vercel project inspect PROJECT --scope TEAM
# For a new, available project only
vercel project add PROJECT --scope TEAM
vercel link --yes --project PROJECT --scope TEAM --cwd public
vercel deploy --yes --cwd public
```

When the user explicitly asks for production, deploy the reviewed output.

```sh
vercel deploy --prod --yes --cwd public
```

Wait for READY. Open the production alias or preview URL in a signed-out browser without bypass tokens. Check the final domain, title, day count, a story and a checkbox after reload. If a sign-in page appears, report the access restriction and inspect the project's protection settings before promising public access.
