# Richie-R Projects website

Premium, mobile-friendly static website for Richard Radebe Projects (Pty) Ltd: marketing, public relations, printing and branding in Pietermaritzburg.

No build step. Open `index.html` in a browser to preview. Hosted on GitHub Pages from the `main` branch.

## Features
- Light and dark mode: follows the visitor's system setting, toggle in the header, choice remembered
- Glowing rounded hero panel, floating info cards, numbered service strip, pill buttons with arrow icons
- Motion: word-by-word headline reveals, fade-up on scroll, magnetic buttons, cursor glow on cards, scrolling marquee, parallax gallery (CSS scroll-driven animations). All motion switches off for visitors who prefer reduced motion.
- Quote form (opens an email to Hlubi.rrc@gmail.com), WhatsApp button, click-to-call, Google Maps link
- SEO: meta description, Open Graph, LocalBusiness schema

## Files
- `index.html`: all page content
- `styles.css`: theme tokens (dark and light), layout, motion
- `main.js`: theme toggle, menu, reveals, magnetic buttons, form
- `assets/logo.svg`, `favicon.svg`: placeholder RR mark; swap in the real logo when available

## Adding real photos
- Hero: replace the `<div class="hero-visual">` block with `<img class="hero-photo" src="assets/hero.jpg" alt="...">`
- Work gallery: put images in `assets/work/` and add `style="--img:url('assets/work/photo.jpg')"` to a `<figure class="tile ...">`
