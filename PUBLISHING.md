# Publishing the portfolio to robertszarek.com

Prepared December 4, 2026 for issue #2. The redesigned site is saved on `codex/issue-2-portfolio-rebuild`; no PR, merge, Pages setting change, or deployment has been made.

## Verified live configuration

- Repository: `SzarR/website`.
- GitHub Pages source: `gh-pages`, root directory, branch-based (`build_type: legacy`).
- Custom domain: `www.robertszarek.com`; HTTPS enforced and certificate approved for both www and apex.
- `https://robertszarek.com/` redirects to `https://www.robertszarek.com/`.
- DNS already points to GitHub Pages (apex A records and www CNAME to `szarr.github.io`). No DNS edits are needed.
- Current production revision: `b4c1b28121fcf121c8cce2e2b6edf3b60a5ec849` (MkDocs deployment, April 16, 2025).
- `SzarR/szarr.github.io` is a separate GitHub Pages site. The existing résumé PDF at `https://szarr.github.io/resume/resume.pdf` returns HTTP 200 and remains untouched.
- The old `github/workflows/ci.yml` is not an active Actions workflow: GitHub requires `.github/workflows/`. It is left untouched as historical source.

## Prepared deployment

`.github/workflows/publish-portfolio.yml` is manual-only. It builds the portfolio, verifies links and image paths, uploads the Pages artifact, and deploys only when run on `main`. Pushing this checkpoint branch does not publish anything.

`portfolio-preview/scripts/build_site.py` creates an ignored `dist/` directory containing the public site. Source Markdown, build scripts, review screenshots, and documentation are excluded. All 36 original blog post slugs are preserved. Old `/experience/`, `/gallery/`, and `/projects/scorify/` entry points redirect to relevant areas; a custom 404 provides Home and Blog links for other obsolete paths. Old archive/category pagination URLs are not duplicated.

## Launch steps after approval

1. Review the checkpoint. Create a PR only when requested, or merge via an explicitly approved alternative. Merge the prepared changes into `main`.
2. In `SzarR/website` → Settings → Pages, change the publishing source from branch-based deployment to **GitHub Actions**. Preserve the custom domain `www.robertszarek.com` and HTTPS enforcement.
3. In Actions, manually run **Publish portfolio** on `main`. The workflow does not run automatically on push.
4. Wait for the Pages deployment to complete. Verify the landing page, theme switch, Contact menu and résumé, Blog filters and post images, Projects, Research, and Certifications at the public domain.
5. Confirm the apex redirect still works and the existing résumé PDF is still accessible.

The current project cards still include placeholder descriptions/images for Semantic modeling and Talent acquisition metrics. The research entry is a short overview with a title-page thumbnail; the complete draft document is not published. The Netflix role has no descriptive paragraph. These are the reviewed content state, not build failures.

## Rollback

The original `gh-pages` branch remains unchanged by the new Actions deployment. To restore the previous site, set Settings → Pages back to **Deploy from a branch**, selecting `gh-pages` and `/ (root)`, then request/review its Pages rebuild. Verify that `gh-pages` still points to the production revision above before doing so. No DNS changes are needed. Do not delete the legacy branch during launch.

## Reproduce locally

```sh
python3 -m venv /tmp/rws-publish-env
/tmp/rws-publish-env/bin/python -m pip install -r portfolio-preview/scripts/requirements.txt
/tmp/rws-publish-env/bin/python portfolio-preview/scripts/build_site.py
python3 -m http.server 8090 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8090/ to preview the actual deployment artifact.
