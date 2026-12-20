# santhosh.dev — personal portfolio

A responsive, terminal-inspired personal website built with plain HTML, CSS and JavaScript.

## Project structure

```text
santhosh-portfolio/
├── index.html
├── css/
│   └── style.css
├── js/
│   └── main.js
├── assets/
│   └── portrait.txt
└── .gitignore
```

## Add your ASCII portrait

Put the generated text file at `assets/portrait.txt`. The website loads it with `fetch()`.

If you need to regenerate it, keep your original photo at `assets/me.jpg` locally and run your Python generator, for example:

```bash
python generate.py assets/me.jpg --width 120 --contrast 1.15 --output assets/portrait.txt
```

The `.gitignore` file excludes the original photo formats but allows `portrait.txt` to be committed.

## Run locally

Run a local HTTP server from the project root (do not open `index.html` directly, because the portrait is loaded with `fetch()`):

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000>.

## Personalize before publishing

1. Edit the education and project descriptions in `index.html` so every detail is accurate.
2. Add your GitHub, LinkedIn and email values to the `CONTACT` object near the top of `js/main.js`.
3. Add repository links to project cards when you are ready to share them.
4. Check the page on a phone and desktop.
5. Keep your original photograph out of Git; publish only `assets/portrait.txt` if you want the ASCII portrait public.

The **Print / save resume** button opens the browser print dialog. Choose **Save to PDF** to create a PDF version.
