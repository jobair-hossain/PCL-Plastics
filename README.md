# PCL Plastics website

Static website for PCL Plastics, Bogura, Bangladesh, in English, Bengali (`/bn/`) and Simplified Chinese (`/zh/`). Hosted on GitHub Pages.

## Editing

The HTML pages are generated, so edit the sources and rebuild:

```
python3 src/build.py
```

| File | What it holds |
| --- | --- |
| `src/content.py` | All text, as (English, Bengali, Chinese) |
| `src/data.py` | Pipe sizes, fitting codes, certificates |
| `src/config.py` | Site address, phone numbers, email |
| `src/icons.py`, `src/scene.py` | Animated icons and the homestead drawing |
| `assets/` | Styles, script, images, video |

## Moving to pclplastics.com

1. Set `SITE_URL` in `src/config.py` to `https://pclplastics.com` and rebuild. This updates the sitemap, canonical links and language links.
2. Add the domain under Settings > Pages, then point the domain's DNS at GitHub Pages.

## Banners

Every page opens with a fixed-size banner. Heights are set once, at the top of `assets/css/site.css`: `--ban0` for the home page and `--ban` for all other pages (phone heights are in the `max-width:720px` block).

Pictures are `assets/img/ban-NAME.webp` (1920 px wide, subject on the right, dark on the left for the text) and `ban-NAME-s.webp` for phones. Which product uses which picture is the `BAN` list in `src/build.py`. The pipe and fitting scenes are 3D illustrations made for this site; the tube-well, pump and bathroom banners use PCL's own product photos.

## Address and map

The address text is `U["address"]` in `src/content.py`. The map, directions link and coordinates are `MAP_URL`, `MAP_DIR` and `MAP_EMBED` in `src/config.py`.
