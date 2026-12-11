# Zeng Hao — Portfolio

A lightweight, static portfolio package. It uses plain HTML, CSS, JavaScript, and local media, so it needs no build step or online services to run.

## Run with XAMPP

1. Copy the `portfolio-site` folder into your XAMPP `htdocs` folder.
2. Start **Apache** from the XAMPP Control Panel.
3. Open `http://localhost/portfolio-site/` in your browser.

You can also open `index.html` directly, but Apache is the better preview of the eventual hosted version.

## Publish with GitHub Pages

1. Create a GitHub repository and upload the contents of this folder.
2. In the repository, open **Settings → Pages**.
3. Choose the `main` branch and `/ (root)` as the publishing source, then save.

All page and media links are relative, so the site works from a folder path as well as a domain root. The package contains no server-side code.

## Pages

- `index.html` — home and selected projects
- `about.html` — biography, education, experience, skills, and contact details
- `castlglide.html`, `contour-wave.html`, `seraph.html`, `arco.html` — project case studies

Project media is in `assets/media`. `assets/manifest.json` records each included image’s source filename. The original source images remain outside this package.
