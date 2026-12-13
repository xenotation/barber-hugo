# Нова дегенерация

[Preview](https://xenotation.github.io/barber-hugo/) · [Topic index](https://xenotation.github.io/barber-hugo/terms/) · [Layout test](https://xenotation.github.io/barber-hugo/layout-test/)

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

The templates and CSS live in `themes/barber-hugo/`. The wordmark is a scalable SVG. The image viewer uses [medium-zoom 1.1.0](https://github.com/francoischalifour/medium-zoom) with its MIT license included. Lora and Roboto are self-hosted with their OFL licenses.
