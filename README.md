# Richie-R Projects website

Premium, mobile-friendly static website for Richard Radebe Projects (Pty) Ltd: marketing, public relations, printing and branding in Pietermaritzburg.

No build step. Open `index.html` in a browser to preview. Hosted on GitHub Pages from the `main` branch.

## Features
- Light and dark mode: follows the visitor's system setting, toggle in the header, choice remembered
- Fixed neon "Richie R Projects" sign behind the page whose tubes light up in a flowing motion (static for reduced-motion visitors)
- Glowing rounded hero panel, floating info cards, numbered service strip, pill buttons with arrow icons
- Motion: word-by-word headline reveals, fade-up on scroll, magnetic buttons, cursor glow on cards, scrolling marquee, parallax gallery (CSS scroll-driven animations). All motion switches off for visitors who prefer reduced motion.
- Contact is email only: "Email us" button (admin@richierprojects.com) and a quote/info form that sends straight to that inbox via FormSubmit (falls back to the visitor's email app if sending fails). The first submission sends a one-time activation email to admin@richierprojects.com that must be confirmed.
- SEO: meta description, Open Graph, LocalBusiness schema

## Files
- `index.html`: all page content
- `styles.css`: theme tokens (dark and light), layout, motion
- `main.js`: theme toggle, menu, reveals, magnetic buttons, form
- `assets/brand/`: the Arch logo (compact for the header, full for the footer; `-dark` = white version for dark backgrounds, `-light` = black version for light backgrounds), RR monogram (mobile header, hero) and favicons

## Adding real photos
- Hero: replace the `<div class="hero-visual">` block with `<img class="hero-photo" src="assets/hero.jpg" alt="...">`
- Work gallery: the six tiles show realistic example concepts from `assets/work/`: AI-generated blank photos with the exact logos composited on by `tools/composite-photos.py`. To show a real project, put the photo in `assets/work/` and change that tile's `<img>` src and alt.

## Glass and neon

- Glass colours are the `--glass-*` variables in `styles.css`, with one set for dark grounds and one for light. Add the class `glass` to an element to use them, and never put glass inside glass.
- The neon glow is baked into `assets/brand/neon-glow-dark.webp` and `-light.webp`. To rebuild it: `node tools/render-brand.js /tmp/brand && python3 tools/make-neon-glow.py /tmp/brand` (create `/tmp/brand` first).
- Brightness of the sign: `--neon-op` and `--neon-glow-op` near the "Neon sign background" comment.
