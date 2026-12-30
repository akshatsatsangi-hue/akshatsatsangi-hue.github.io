# Akshat Satsangi — professional portfolio

An independent, responsive, zero-dependency static portfolio for GitHub Pages. It presents enterprise Oracle EBS experience, selected public projects, current AI learning and ongoing doctoral research. Project evidence and limitations are identified; the site includes no credentials, private contact details, employer source code, or restricted research material.

## Preview and test locally

Open `index.html` directly in a modern browser, or use a local static server:

```sh
python -m http.server 8000
```

Visit http://localhost:8000. For structural and integrity checks:

```sh
python -m unittest discover -s tests -v
```

No npm packages, tracking, APIs, account login, or external image/font loading are required.

## Publish to GitHub Pages

1. Verify the signed-in GitHub account is `akshatsatsangi-hue` and check that the `akshatsatsangi-hue.github.io` repository does not exist yet, including private repositories.
2. Create that public repository and upload this folder's **contents** (not the enclosing folder) to the main branch.
3. Open **Settings → Pages**; under Build and deployment, choose **Deploy from a branch**, `main`, `/(root)`, then Save.
4. Wait for the Pages deployment to succeed and check https://akshatsatsangi-hue.github.io/ on desktop and mobile. If an existing user site is discovered, use a distinct `portfolio-website` repository and its project Pages URL instead. Do not overwrite existing pages.

The root-relative site is intentionally free of dependencies, and all asset URLs are relative so that it also works on a project Pages URL. The empty `.nojekyll` file disables Jekyll processing.

## Content and attribution

The design and source were independently implemented with AI assistance for Akshat Satsangi. General inspiration: the concept of a personal site hosted on GitHub Pages, as seen in [Achint Satsangi's website repository](https://github.com/achintSatsangi/me). No third-party source or visual assets were copied; all diagrams and styling are original. The original website source is distributed under MIT; personal profile text and third-party brands are excluded from the code license.

Project descriptions and test status are supported by the public [GitHub profile](https://github.com/akshatsatsangi-hue) and source READMEs, checked 29 December 2026. Profile and career history are based on the owner's professional information. Credentials are described by type, and areas of current learning are explicitly separated from established work.

- [ERP–WMS reconciliation](https://github.com/akshatsatsangi-hue/erp-wms-reconciliation)
- [Local organizer](https://github.com/akshatsatsangi-hue/local-document-organizer)
- [Job tracker demo](https://github.com/akshatsatsangi-hue/job-tracker-demo)

## Maintenance

Update project demonstrations when their public repositories or tests change. Add verified credentials only. Never include private participant data, contact information, credentials or proprietary material. Review mobile and desktop layout and rerun the tests before publishing.


### Hero background
The decorative video is an original procedural illustration of a thermal measurement field, not recorded experimental data or conference footage. It is generated with `scripts/render_hero.py` (Python, NumPy, FFmpeg; pass the path to the FFmpeg binary). The silent H.264 clip loops seamlessly over ten seconds and has a lightweight still poster; reduced-motion preferences are respected and motion can be paused. All hero assets are local to this repository.
