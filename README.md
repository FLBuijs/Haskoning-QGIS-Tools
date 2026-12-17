# Haskoning QGIS Plugins (public GitHub Pages repository)

## Setup
1. Create a **public** GitHub repository, for example `haskoning-qgis-plugins`, and upload these files to its `main` branch.
2. In GitHub Settings > Pages, set Source to **GitHub Actions**.
3. In Settings > Secrets and variables > Actions > Variables, add `PAGES_BASE_URL` with your **actual** Pages site root URL, e.g. `https://YOUR-ACCOUNT.github.io/haskoning-qgis-plugins` (no trailing slash).
4. Run the **Publish QGIS plugin repository** workflow (Actions tab) or push to `main`.
5. After deployment, open `https://YOUR-ACCOUNT.github.io/haskoning-qgis-plugins/plugins.xml` to confirm XML is served.
6. In QGIS: Plugins > Manage and Install Plugins > Settings > Add. Name `Haskoning QGIS Plugins`; URL is the `plugins.xml` HTTPS URL from step 5. Reload repository.

## Publish an update
- Change `version=` in the plugin's `metadata.txt`, package it with a single top-level Python plugin directory, and put the new ZIP in `plugins/`.
- Remove the previous ZIP for the same plugin from `plugins/`. The generator enforces one release per plugin.
- Commit and push. GitHub Actions regenerates `plugins.xml` and deploys the ZIPs to Pages.
- QGIS checks for available plugin upgrades; users install upgrades in Plugin Manager.

## Important
- **Public means public**: all source, models and ZIPs published here can be downloaded by anyone. Remove internal data, network paths, secrets, and copyrighted branding without permission before publishing.
- The included Network Model Library v3.6.0 is the previously built development package and has **not been runtime-tested in QGIS**. Test it before sharing publicly.
- Model updates can remain on your internal SharePoint/OneDrive folder; this repository distributes only the plugin code.
- If your Pages site uses a custom domain or different path, set `PAGES_BASE_URL` to the exact live root URL.
