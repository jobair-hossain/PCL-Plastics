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
| `src/data.py` | Pipe sizes, fitting codes, certificates, awards |
| `src/config.py` | Site address, phone numbers, email |
| `src/content.py` (`TEAM`) | Leadership names, roles and photos on the About page |
| `src/icons.py`, `src/scene.py`, `src/drawings.py` | Animated icons, the homestead drawing, fitting dimension drawings |
| `assets/` | Styles, script, images, video |

## Moving to pclplastics.com

1. Set `SITE_URL` in `src/config.py` to `https://pclplastics.com` and rebuild. This updates the sitemap, canonical links and language links.
2. Add the domain under Settings > Pages, then point the domain's DNS at GitHub Pages.

## Colours, dark mode and daylight mode

Daylight mode is the default. The sun and moon button in the header switches to dark mode, and the choice is remembered on that device. All colours are set once at the top of `assets/css/site.css`: the first block is dark mode, the second (`data-theme=light`) is daylight mode.

## Banners and pictures

Every page opens with a fixed-size banner. Heights are set at the top of `assets/css/site.css`: `--ban0` for the home page and `--ban` for all other pages (phone heights are in the `max-width:720px` block). Which product uses which banner is the `BAN` list in `src/build.py`.

Pictures come in pairs, one for each mode:

| File | Used for |
| --- | --- |
| `NAME.webp`, `NAME-l.webp` | Product picture, 1600 x 1200, dark and daylight |
| `NAME-s.webp`, `NAME-s-l.webp` | The same at 800 x 600 for cards and phones |
| `ban-NAME.webp`, `ban-NAME-l.webp` | Banner, 2400 px wide, subject on the right |
| `ban-NAME-s.webp`, `ban-NAME-s-l.webp` | Banner for phones |

The product and banner pictures are 3D illustrations modelled on PCL's own products and catalogue. To use a real photo instead, save it under the same four names.

## Certificates and awards

Certificates are the `CERTS` list and awards are the `AWARDS` list in `src/data.py`. To add an award, add one line to `AWARDS`, put its picture in `assets/img/`, and rebuild. The instructions are beside the list.

## Catalogue

The online reader shows `assets/img/cat-01.webp` to `cat-11.webp` (with `-m` and `-t` smaller copies). Page titles are `CATP` in `src/content.py`. The PDF is `downloads/PCL-Plastics-Catalogue.pdf`.

## Address and map

The address text is `U["address"]` in `src/content.py`. The map, directions link and coordinates are `MAP_URL`, `MAP_DIR` and `MAP_EMBED` in `src/config.py`.
