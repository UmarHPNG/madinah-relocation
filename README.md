# Madinah Relocation — website

Bilingual (English + Arabic RTL) static site built from the developer handover v1.1.

## Build
```
pip install jinja2
python3 src/build.py      # writes dist/ (90 pages: English at root, Arabic under /ar/)
```
Deploy `dist/` to Vercel (`vercel.json` turns on clean URLs: `/our-story`, `/services/home-finding`).

## Structure
- `src/content/` — all copy, EN + AR side by side (`services.py`, `journeys.py`, `common.py`). Page copy lives in `src/templates/*.html` as `t('English', 'Arabic')`.
- `src/templates/` — Jinja templates: one per page type; `service.html` and `journey.html` render the 20 services and 7 journeys.
- `src/assets/` — `site.css` (design system, logical properties for RTL), `site.js` (map hero, menus, wizard, filters, quote builder), self-hosted fonts.

## Replace before launch
- Photo slots: every `data-asset-slot` attribute names the asset path from handover §22 (e.g. `our-story/founders/FOUNDERS_PHOTO_01`).
- Logo: `src/icons.py` `logo_mark()` is a stand-in drawn from the raster; swap in the designer's SVG.
- Contact details, prices, partner listings, legal texts: marked "to be confirmed" in the copy.
- Forms (plan, contact, partner, newsletter) validate in the browser but are not connected to a CRM yet.
- Arabic copy is a draft translation and needs native review.
