# Richie-R Projects website

One-page website for **Richie-R Projects** (Richard Radebe Projects (Pty) Ltd): marketing, public relations, printing and branding in Pietermaritzburg.

Plain HTML, CSS and JavaScript. There is no build step, so it runs on GitHub Pages as it is.

## Run it locally

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

## Publish on GitHub Pages

1. Push this repository to GitHub.
2. Go to **Settings → Pages**, choose **Deploy from a branch**, pick the branch and the `/ (root)` folder, then save.
3. The site goes live at `https://<user>.github.io/<repo>/`.

If the address is different (for example a custom domain), update the `canonical`, `og:url`, `og:image` and JSON-LD `url`, `logo` and `image` values near the top of `index.html`.

## Swapping in real images

All images are in `assets/images/`. Replace a file with one of the **same name** and the site picks it up.

| File | Where it shows | Notes |
|---|---|---|
| `logo-mark.svg` | Nav, footer, favicon | Placeholder "RR" mark in the brand red. Replace with the official logo. |
| `hero-subject.webp` | Hero, right-hand side | Use a **cut-out** photo (transparent background) so the red glow shows behind it. About 1000px wide. |
| `portfolio-01-wall-mural.jpg` to `portfolio-06-print-collateral.jpg` | Portfolio gallery | Portrait photos (4:5, about 960×1200) work best. |
| `og-image.jpg` | Link previews on WhatsApp, Facebook etc. | 1200×630. |

When you swap a portfolio photo, also update its caption and the `alt` text in `index.html` (search for `placeholder image`).

## Content

Every fact on the page comes from the company profile deck: services, about, vision, mission, why choose us and contact details. No clients, numbers or claims were added.

Assumption to check: the WhatsApp links (floating button, contact list, quote form) use the same number as the phone line, **073 156 0260**. If WhatsApp runs on a different number, search `index.html` and `assets/js/main.js` for `27731560260` and change it.

## How it works

- **Light and dark mode**: follows the visitor's system setting. The sun/moon button switches theme, and the choice is remembered in `localStorage`. A small inline script in `<head>` applies it before the page draws, so there is no flash of the wrong theme. All colours are CSS variables at the top of `assets/css/styles.css`.
- **Quote form**: there is no server, so the form opens WhatsApp or the visitor's email app with the message already written. Nothing is stored.
- **Motion**: smooth scrolling ([Lenis](https://github.com/darkroomengineering/lenis), stored locally in `assets/js/vendor/`), headline line reveals, fade-ups, magnetic buttons, a service marquee and slow image parallax. All of it switches off for visitors who have "reduce motion" turned on.
- **Fonts**: Space Grotesk (headings) and Inter (body), stored locally in `assets/fonts/` (SIL Open Font License).

## Files

```
index.html
assets/
  css/styles.css
  js/main.js
  js/vendor/lenis.min.js
  fonts/            Space Grotesk + Inter (woff2)
  images/           logo, hero, portfolio and share image placeholders
```
