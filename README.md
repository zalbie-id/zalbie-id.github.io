# Zalbie

The website https://zalbie-id.github.io (GitHub Pages, plain HTML, no libraries).

- `build.py`: texts and layout of the home page. It writes `index.html` (English, the default) and `id/index.html` (Indonesian): change `build.py`, then run `python3 build.py`.
- `img/`, `video/`: pictures and clips from the Slamorb repository. `font/`: Fredoka, with its licence.
- `games/slamorb/privacy/index.html`: privacy policy of Slamorb. It is a copy of `app/store/privacy.html` in the Slamorb repository, with a link to the home page: change both.
- A new game gets its own folder: `games/<name>/privacy/`.
