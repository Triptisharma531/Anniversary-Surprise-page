# Anniversary Surprise Web Page 🎁

A responsive, single-page interactive web app made as a personal anniversary gift. The visitor taps a gift box, the lid opens, confetti bursts, a soft melody plays and a photo-and-wishes page is revealed.

Also includes a small Python script that generates a 1080×1920 anniversary poster (WhatsApp Status size).

> **Note:** The original project used real family photos and a copyrighted song. For privacy and copyright reasons, **this repository uses dummy placeholder images** and an **original melody generated in code**. No third-party audio is used. To personalise it, replace the dummy photos with your own.

## Features
- Animated gift box with a lid-opening effect (CSS animations)
- Confetti particle effect (HTML5 Canvas + JavaScript)
- Background melody generated with the Web Audio API, with a mute/unmute button
- Polaroid-style photo layout and floating hearts background
- Mobile-first, responsive layout
- Accessibility: keyboard focus styles, `aria-label`s and `prefers-reduced-motion` support
- Single self-contained `index.html`, easy to share or host

## Technologies Used
| Area | Technology |
|------|------------|
| Structure | HTML5 |
| Styling & animation | CSS3 (keyframes, gradients, flexbox, media queries) |
| Logic | JavaScript (ES6), Canvas API, Web Audio API |
| Fonts | Google Fonts |
| Poster generator | Python 3, Pillow |

## Project Structure
```
├── index.html            # complete web page (HTML + CSS + JavaScript in one file)
├── poster_generator.py   # creates the status poster
├── images/               # dummy placeholder photos used by the poster script
├── screenshots/          # screenshots of the page and a sample poster
└── README.md
```

## Screenshots
| Gift box | Surprise page | Poster |
|---|---|---|
| ![Gift box](screenshots/gift_box.png) | ![Surprise page](screenshots/surprise_page.png) | ![Poster](screenshots/sample_poster.png) |

## How to Run
**Web page:** download the repository and open `index.html` in a browser (or use the VS Code Live Server extension), then tap the gift box.

**Poster generator:**
```bash
pip install pillow
python poster_generator.py
```
The poster is saved as `anniversary_poster.png`. To use your own photos, change `PHOTO_1` and `PHOTO_2` in the script.

## Live Demo
Enable GitHub Pages (Settings → Pages → Deploy from branch → `main`) and add your link here:
`https://<your-username>.github.io/<repo-name>/`

## What I Learned
- Building animations with CSS keyframes and transitions
- Drawing and animating particles on an HTML5 canvas
- Generating sound programmatically with the Web Audio API
- Making layouts responsive and accessible
- Image processing and text layout with Python (Pillow)

## Author
**Tripti Sharma**
