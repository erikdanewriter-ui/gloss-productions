# Gloss Productions website

Plain HTML, CSS and JavaScript. No framework and no build step on the server: GitHub Pages serves these files as they are.

## What is here

- `index.html`: home
- `slate/`, `process/`, `about/`, `contact/`: the inner pages
- `films/so-far-out-to-sea/`: the first film page (the template for the other four)
- `assets/css/gloss.css`: every color, font and spacing value, set at the top
- `assets/js/gloss.js`: hero crossfade, carousels, image viewer, Vimeo players
- `assets/img/`: web-sized images (WebP, two sizes each)
- `assets/brand/`, `assets/films/`: Gloss logo and film wordmark SVGs, placed from the master files
- `assets/fonts/`: Fraunces, Source Serif 4 and Jost (SIL Open Font License), hosted here
- `.nojekyll`: tells GitHub Pages to serve the files as they are
- `build.py`: the page generator Claude uses to write the pages. You never need to run it.

## Videos

All video is embedded from Vimeo (set to Embed only). Video IDs live in `build.py` under `VIMEO`.

## Masters

Full-resolution images and video stay in `Gloss Productions\` on Erik's computer. Only web-sized copies are in this repo.
