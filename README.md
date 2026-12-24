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
