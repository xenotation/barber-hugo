# Barber Hugo · Нова дегенерация

A Hugo edition of [Нова дегенерация](https://blog.newdegeneration.xyz/) with the original 19 published posts, 7 drafts and 52 topic archives. The source is [xenotation/newdegen at efa3af3](https://github.com/xenotation/newdegen/tree/efa3af351ee2a1169032da3ff60eb853a258b467). The original blank Jekyll post template is replaced by a Hugo archetype.

## Editing

Edit articles in content/posts and layouts in themes/barber-hugo. Run `python3 prepare.py` before your first local build. It copies terms.md into content, unpacks only fonts, the icon and the wordmark from barber-source.zip and restores missing image assets by checksum from the original repository. Run it again after changing terms.md. The older site-import.zip is unused.

## GitHub Pages

Use **Settings → Pages → Source → GitHub Actions**. The first push to main runs the Pages workflow. If Pages was enabled later, run **Actions → Publish Barber Hugo → Run workflow** on main. The job installs the checksum-verified Hugo Extended 0.128.2, builds for the repository path, checks local links, image sources, headings, JSON-LD and XML, then publishes only dist. Every subsequent push to main rebuilds the site.

GitHub Pages is a public mirror while the original domain is live. It sends a noindex directive on each page and preserves the original canonical URLs. No DNS or custom domain is set. The seven articles marked draft stay out of HTML, archives and feeds. Their source files are visible to anyone who can read the repository, as in the original repository.

## Netlify

Import main and enable form detection under Forms in Netlify, then deploy. Submissions appear under newsletter. Only a production build on https://blog.newdegeneration.xyz/ enables indexing. Edit the glossary directly in [terms.md](terms.md). Each entry links to a post by directory name.

## Run it

Use Hugo Extended and Python 3. Tested with Hugo Extended 0.128.2. No Hugo plugins, package manager or frontend build dependencies are required.

~~~sh
python3 scripts/build.py --base-url http://127.0.0.1:1313/
python3 scripts/serve.py
~~~

Open http://127.0.0.1:1313/. On Windows use "py -3" in place of "python3" if needed. The build writes to "dist/". The included preview server serves that directory and resolves the extensionless post URLs. For editing Markdown with live reload, "hugo server" also works with the generated ".html" post links. Use the Python build and preview for checking encoded topic paths.

To use the theme in another site, copy "themes/barber-hugo/" into its "themes/" directory and adapt the configuration in "hugo.toml". The publication images and the site favicon live in the site's "assets/" and "static/" directories.

## Write a post

~~~sh
hugo new content posts/example/index.md
~~~

~~~yaml
title: "Заглавие"
date: 2026-11-17T12:00:00+02:00
url: "/example.html"
description: "Описание за търсене и социални мрежи."
excerpt: "Кратък текст за картата на началната страница."
tags: ["ник ланд", "кибернетика"]
cover:
  src: "cover.webp"
  alt: "Какво се вижда на изображението"
  caption: "Надпис към изображението"
  credit: "Име на фотографа"
~~~

Put "cover.webp" next to "index.md". Leave "draft: true" until the post is ready. The post template takes the site author by default. For a translation, set the original author or authors in "authors" and add a "translation" block. A separate translator can be supplied as "translation.translator" with "name" and optional "url". The default translator is the site author.

~~~yaml
authors:
  - name: "Ник Ланд"
    alternateName: "Nick Land"
  - name: "Сади Плант"
    alternateName: "Sadie Plant"
translation:
  title: "Cyberpositive"
  language: "en"
  url: "https://www.sterneck.net/cyber/plant-land-cyber/"
~~~

Add a Tufte sidenote anywhere in a post or an intro in "content/_index.md" or a topic's "_index.md". Use a short paragraph of Markdown inside the shortcode.

~~~markdown
Изречение с пояснение.{{< sidenote >}}Пояснение с *курсив* или [връзка](https://example.com/).{{< /sidenote >}}

Източник в бележка под линия.[^source]

[^source]: Библиографска справка.
~~~

Sidenotes are set in the right margin from 1024 px. At smaller widths the same numbers lead to "Бележки към текста" above the independent "Бележки под линия" section. Both use normal anchor links.

## Keep the published URLs and metadata

- The default production origin is "https://blog.newdegeneration.xyz/". Change "baseURL" only if the origin is changing. Use the existing post slug, including any historical spelling. For the original "/re-process-map" use "url: /re-process-map.html" in Hugo. The generated HTML file serves at "/re-process-map" on a clean-URL host. A post with a genuinely canonical ".html" URL can set "keepHtmlExtension: true".
- Keep topic URLs under "/tag/". A term's folder is Hugo's normalized tag, while "url" in its "_index.md" controls the legacy path. The topic at "content/tags/ник-ланд/_index.md" uses "url: /tag/ник%20ланд/". The build writes a folder with a literal space for static hosting. Set "url" explicitly when the old slug differs from the display title.
- Use "seoTitle" and "seoDescription" to carry over existing search and social metadata independently of the post title and preview excerpt. Use "lastmod" for actual edits, "canonical" for a duplicate with a different preferred URL, and "noindex: true" for pages you want excluded. Published terms remain indexable by default when indexing is enabled for the site.
- Use the previous image URL for an image that is already discoverable. For example, put an existing "/assets/images/example.jpg" at "assets/assets/images/example.jpg" and set "cover.src" to its public path. Local images get responsive variants, width and height, and descriptive alt text supplied in Markdown or front matter. The original files stay available. "socialImage" can override the sharing image. Covers and rendered Markdown images are included in the production image sitemap.
- The site outputs "/feed.xml" and uses 12 entries per page to preserve the landing archive's "/page/2/" pattern. Add redirects only where you decide to retire an old route. Carry over existing verification files when replacing the live site.
- For a primary-domain build use indexable = true and keep primaryOrigin empty. The GitHub workflow overrides both parameters for the secondary host. Before changing the primary domain, reconcile any non-blog routes separately. The old about page, tests, categories and tracking scripts are outside this theme.
- To edit the block logo, change themes/barber-hugo/assets/wordmark.txt and run python3 scripts/wordmark.py. The resulting SVG scales without depending on installed fonts. The email uses static/wordmark.png, a double-resolution copy for email clients. Re-export it from the SVG if the design changes.

The metadata follows MoonBooth's public Hugo SEO guidance and the Porteur Hugo SEO guide. The site emits self-canonicals, Open Graph and Twitter cards, sitemap and robots files, and Blog, CollectionPage and BlogPosting JSON-LD. Translation records include the original author, translator and source work when provided.

- https://moonbooth.com/hugo/seo-theme-documentation/
- https://porteur.ai/guides/hugo-seo
- https://developers.google.com/search/docs/appearance/google-images

## One newsletter for the blog and portfolio

Open newsletter/issue.html to preview the dark, single-column email. Edit the post excerpt and event block there. Once the images are hosted, run the command below with the actual base URL. Paste newsletter/send.html into your mailing provider and replace the unsubscribe placeholder with its merge tag. The script does not send anything.

~~~sh
python3 newsletter/export.py https://xenotation.github.io/barber-hugo/
~~~

On Netlify the email form sends directly to Netlify Forms. Keep form detection enabled. Configure email notifications in the project settings if desired. Requests remain private and require manual mailing list management. The following mail app fallback applies on GitHub Pages.
The footer opens the signup panel immediately. It also opens once per tab after five visible minutes on the same page. By default the visitor can start a request using their mail app and the blog's public contact address. The visitor must send it and subscriptions are handled manually. To connect a shared mailing list, enter its public subscription POST URL in params.newsletter.action and set emailField. Extra public provider fields go under params.newsletter.fields. Use that same list for the portfolio. Keep all private credentials out of the site.

## Exhibition updates

The Pages workflow checks the Bulgarian portfolio RSS feed daily for new work pages with ExhibitionEvent data. It skips archived slugs and existing posts, commits new announcements under content/posts/portfolio and publishes the updated site. Run python3 integrations/portfolio/sync.py for a manual check. The scheduled job alone has repository write permission.

## Migration notes

Historical URL spellings, dates and SEO descriptions are retained. The source had 29 glossary notes and hover annotations, now accessible separately from the footnotes. Seven missing images were recovered from commit c2bff76 of the original repository. The unresolvable /humpta-tadum reference is plain text. The Coils of the Serpent has references 49, xix and xx without definitions in the source. These markers remain visible without invented citations. A repeated LE3 entry follows the published reading of Terminator vs Avatar.

Barber design by Thomas Vaeth / Samesies, MIT. See the theme license and the notices in static/fonts. The posts, translations and artwork retain their original attribution and rights.
