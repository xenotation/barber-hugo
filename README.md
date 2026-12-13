# Нова дегенерация

[Preview](https://xenotation.github.io/barber-hugo/) · [Topic index](https://xenotation.github.io/barber-hugo/terms/) · [Layout test](https://xenotation.github.io/barber-hugo/layout-test/)

## Local editing in VS Code on Windows

Install [Git](https://git-scm.com/download/win). Download [Hugo Extended 0.128.2 for Windows x64](https://github.com/gohugoio/hugo/releases/download/v0.128.2/hugo_extended_0.128.2_windows-amd64.zip) and extract `hugo.exe` to `C:\Hugo`.

1. In VS Code press **Ctrl+Shift+P**, run **Git: Clone** and paste `https://github.com/xenotation/barber-hugo.git`.
2. Select a parent folder and open the cloned repository. If you already have this clone, use **Git: Pull** in it instead.
3. In **Terminal → New Terminal** run `C:\Hugo\hugo.exe server` and open [localhost:1313](http://localhost:1313/).
4. Save edits to refresh the browser. Use **Ctrl+C** in the terminal to stop the server. In Source Control, stage the intended files, commit and push to publish.

## Writing

Edit `content/posts/<slug>/index.md` or use Decap at `/admin/`. Keep the existing URL when editing a published post. Drafts are excluded from the site and feed, but their Markdown is public on GitHub.

```yaml
---
title: "Заглавие"
subtitle: "По-малко второ заглавие"
date: 2026-12-01T10:00:00+02:00
description: "Кратко описание на текста."
tags: ["Ник Ланд"]
cover:
  src: "cover.jpg"
  alt: "Описание на изображението"
---
```

The optional subtitle appears below the main title. Leave it blank to hide it. Set the line below the site logo separately in **Настройки → Сайт и автор → Публикация**.

Put the cover and other images beside the post's `index.md`. Keep the exact original spelling and capitalization, including spaces. For example, put `AOE.jpg` in `content/posts/aoe/`. Use the filename alone in Markdown.

```md
![Описание](photo.jpg "Надпис")
![Описание](<The Eye of Silence.jpg>)

Текст{{< sidenote >}}Странична бележка.{{< /sidenote >}}
Още текст[^1].

[^1]: Бележка под линия.
```

On small screens, sidenotes appear as endnotes before the footnotes. The [legacy image map](data/legacy.yaml) keeps existing public paths and points to the originals until you copy each file. Local files take precedence. New posts need no mapping.

Original work defaults to Никола Стоянов. For a translated work, specify the original authors and source separately. The default translator is Никола Стоянов.

```yaml
authors:
  - name: CCRU
    type: Organization
translation:
  title: AOE
  language: en
```

Each topic has one `content/tags/<slug>/_index.md`. Keep existing topic keys and URLs. Edit the display title and description there. The index and sidebar update automatically.

## Photo essays

The art blog is off by default. In Decap go to **Настройки → Сайт и автор → Изключени раздели** and remove **Арт блог** to enable it. Add it back to disable the section. Under **Публикация**, **Покажи връзка към публикувания арт блог** hides or shows the navigation link independently.

In `hugo.toml`, set `ignoreFiles = []` to enable the section or restore the original line to hide it. Set `showArtLink = false` to hide only its link. These switches control the built site. Files committed to the public repository, including static tiles and drafts, remain public.

Create a series at `content/art/<slug>/index.md` or run `hugo new content art/example/index.md`. The two existing series are drafts. Preview drafts locally with `hugo server -D` after enabling the section. Set `draft: false` on individual posts when ready. Each series has a cover, optional ordered gallery and optional Markdown. Photographs in the text extend beyond the reading column.

```yaml
cover:
  src: cover.jpg
  alt: "Дървета, заснети от движещ се влак"
  caption: "Велосиферо, 2018"
  credit: "Никола Стоянов"
gallery:
  - src: detail.jpg
    alt: "Детайл от серията"
    caption: "Втори кадър"
    dzi: /tiles/example/detail.dzi
```

Open an image to browse with the arrows or keyboard. Use + and − to zoom, drag to pan, 0 to reset and Escape to close. Captions and credits stay below the image. Ordinary photos need no extra setup.

### Very large images

Use a normal preview JPEG in the post folder. For a tiled cover or gallery image, create a Deep Zoom pyramid with [libvips](https://www.libvips.org/). For example, from the project root in PowerShell, with the original TIFF outside the repo, run

```powershell
New-Item -ItemType Directory -Force static/tiles/example
vips dzsave ../original.tif static/tiles/example/detail --tile-size 256
```

Keep the generated `detail.dzi` and `detail_files/` together. Enter `/tiles/example/detail.dzi` in the photo's Deep Zoom field. A full HTTPS URL also works if the tile host allows cross-origin requests. [OpenSeadragon](https://github.com/openseadragon/openseadragon) loads from jsDelivr only when a tiled image opens. The preview remains usable if the viewer or descriptor fails to load.

## Build and preview

Run `hugo server` for local editing. For deployment use Hugo Extended 0.128.2 and Python 3.

```sh
python3 scripts/build.py --base-url https://blog.newdegeneration.xyz/
python3 scripts/check.py --base-url https://blog.newdegeneration.xyz/
```

The build preserves tag paths with spaces and writes to `dist/`. The checker verifies internal links, images, headings, canonical tags, JSON-LD and XML. The public GitHub Pages mirror and preview deploys use noindex. Only a production Netlify deploy on the original domain enables indexing.

## Netlify

1. Import [this repository](https://github.com/xenotation/barber-hugo) on branch `main`. Build settings are in `netlify.toml`.
2. Enable form detection before deploying. Add an email notification for verified submissions to the `newsletter` form. The hidden subject is `[NEWDEGEN] New subscriber`. Submissions stay in Netlify Forms. Send issues manually.
3. For Decap, configure the GitHub OAuth provider for this Netlify site with callback `https://api.netlify.com/auth/done`. Store the OAuth secret in Netlify. The site domain in `static/admin/config.yml` must match the configured domain.
4. Sign in at `/admin/` with a GitHub account that has write access. Publishing commits to `main`.

The Netlify signup opens after five visible minutes on one page, once per tab session. The footer button also opens it. Change the delay, prompt and subject under **Публикация → Абонамент**. GitHub Pages has no form handler, so the preview omits the prompt.

## Theme

The templates and CSS live in `themes/barber-hugo/`. The wordmark is a scalable SVG. Lora and Roboto are self-hosted with their OFL licenses.
