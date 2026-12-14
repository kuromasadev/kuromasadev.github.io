# kuromasadev.github.io

## about
Passion project to upgrade my previous portfolio at www.albertorafaelponce.com to something that better speaks to my direction.

## inspiration and reference
using the Four Typos experience as a baseline to implement in my own product and design works. Check out his work at https://qihangfan.github.io/index.html

## Local preview

This is a static GitHub Pages site with no build or package dependencies.

```sh
python -m http.server 8765
```

Open http://localhost:8765. The home page, section pages, project pages and About page share `css/portfolio.css`.

## Project navigation

The sidebar is included directly in each public page, so project titles and links work without JavaScript. It stays fixed beside the content on desktop and becomes a sticky project panel above the content on small screens. On phones, swipe the project titles horizontally to browse the list.

Edit the project names and groups in `content/projects.json`, then rebuild the navigation:

```sh
python scripts/build_navigation.py
```

When adding a page, include the `project-navigation:start` and `project-navigation:end` HTML comment markers before running the script. Also add the project to its section's main project list.

## Images and animation

- The home and section pages use WebP stills from the existing videos in `Materials/Posters`.
- Section MP4s are requested only after pressing **Play animation**. Navigation never waits for video. `JavaScript/optionalAnimation.js` handles play, stop, background-tab pausing and playback failures.
- Project images use responsive WebP previews in `Materials/Projects`. The first image loads normally; subsequent images load lazily. Each image links to its unmodified, full-resolution original.
- Project pages retain the authored export content with shared styles, rather than duplicating the Obsidian application CSS and scripts on every page.

`Pages/Template.html` and the older CSS/JavaScript are retained as unused reference material; public pages do not load them.
