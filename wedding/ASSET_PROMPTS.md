# ASSET_PROMPTS.md — AI artwork prompts

The site ships with **locally generated stand-in artwork** in `assets/` (ornate arches, mandalas, florals, palace skyline, diya, lantern, demo gallery scenes) so nothing is ever broken. The three main characters and the five event illustrations are only *ornate empty frames* until you generate real art.

**To upgrade: generate an image, save it with the exact filename below, overwrite the file in `assets/`. No code changes needed.**

## Global style suffix (append to every prompt)
> Royal Indian wedding art, deep royal maroon and antique gold palette with champagne and ivory highlights, rich cinematic warm lighting, ultra detailed, premium Instagram digital wedding invitation illustration style, **no text, no letters, no watermark, no logo**.

For "transparent PNG" items, add: *isolated subject on a pure flat white background (remove the background afterwards at remove.bg / Photoshop / Canva) so it can be a transparent PNG.*

## Essential artworks (15)

| # | File | Size | Type |
|---|------|------|------|
| 1 | palace-bg.jpg | 900x1600 (9:16) | JPG |
| 2 | ganesh.png | 800x1100 | transparent PNG |
| 3 | bride.png | 800x1100 | transparent PNG |
| 4 | groom.png | 800x1100 | transparent PNG |
| 5 | couple.png | 900x1100 | transparent PNG |
| 6 | event-haldi.png | 700x700 | transparent PNG |
| 7 | event-mehendi.png | 700x700 | transparent PNG |
| 8 | event-sangeet.png | 700x700 | transparent PNG |
| 9 | event-wedding.png | 700x700 | transparent PNG |
| 10 | event-reception.png | 700x700 | transparent PNG |
| 11 | floral-corner.png | 700x700 | transparent PNG |
| 12 | mandala.png | 1000x1000 | transparent PNG |
| 13 | divider.png | 900x90 | transparent PNG |
| 14 | pattern.png | 360x360 seamless | transparent PNG |
| 15 | petal.png + marigold.png | 90x130 / 140x140 | transparent PNG |

(Optional upgrades of small decor: `diya.png` 320x300, `lantern.png` 200x460. Gallery: `gallery-1..6.jpg`, 4:5 — just use your real photos.)

## Prompts

**1. palace-bg.jpg** — Vertical 9:16 cinematic background: a grand Rajasthani royal palace with onion domes, chhatris and arched windows glowing warm gold at dusk, reflected in a calm lake, deep maroon and amber twilight sky with faint stars, soft haze, empty foreground, no people.

**2. ganesh.png** — Lord Ganesha seated on a golden lotus, serene face, ornate gold crown and jewellery, maroon and gold silk, soft golden aura, front-facing, symmetrical, traditional Indian temple-art style with modern polish, full figure with lotus base.

**3. bride.png** — Indian bride, full-length front view, deep red and gold bridal lehenga, heavy kundan jewellery, maang tikka, nath, red dupatta, mehendi hands folded in namaste, graceful pose, elegant illustrated style (not photographic), face kept simple and serene.

**4. groom.png** — Indian groom, full-length front view, ivory and gold sherwani with maroon stole, embroidered turban with kalgi/sarpech, pearl mala, hands folded in namaste, regal pose, elegant illustrated style matching the bride.

**5. couple.png** — Indian bride and groom standing close together in a loving royal pose, matching the bride and groom outfits above, a shower of marigold petals around them, full length, illustrated style, wider composition (about 9:11).

**6. event-haldi.png** — Circular medallion illustration for Haldi ceremony: brass thali with turmeric paste, marigold flowers, mango leaves and a small kalash, bright yellow and gold, symmetrical, centred in a round ornate gold border.

**7. event-mehendi.png** — Circular medallion for Mehendi: a pair of hands decorated with intricate henna, a mehendi cone, green leaves and paisley motifs, green and gold, round ornate gold border.

**8. event-sangeet.png** — Circular medallion for Sangeet: dholak drum, dandiya sticks, ghungroo and a dancing silhouette's bangles, magenta and gold, festive, round ornate gold border.

**9. event-wedding.png** — Circular medallion for the wedding ceremony: ornate mandap with fire pit (havan), floral pillars, kalash and red-gold drapes, saffron and maroon, round ornate gold border.

**10. event-reception.png** — Circular medallion for Reception: elegant champagne goblets, gold chandelier, royal throne-style sofa and rose-gold florals, champagne and gold, round ornate gold border.

**11. floral-corner.png** — Top-left corner ornament only: marigold, rose and jasmine cluster in the corner with a gold vine and leaves running along the top and left edges, 1:1, rest transparent. (The site mirrors it to the other corners.)

**12. mandala.png** — Large symmetrical antique-gold lotus mandala, fine line work, semi-transparent feel, no background, centred, 1:1.

**13. divider.png** — Thin horizontal ornamental divider: centre lotus/diamond with symmetrical gold scrolls fading to both ends, 10:1, no background.

**14. pattern.png** — Seamless tileable subtle gold jaali lattice (overlapping circles / Mughal trellis) on transparent background, low contrast.

**15. petal.png / marigold.png** — (a) single rose petal, top view, pink-crimson with soft shading; (b) single marigold flower, top view, orange-yellow. Each isolated, transparent.

## Replacing other content
- **Music:** replace `assets/wedding-music.mp3` (or change `CONFIG.music.src`). The bundled track is a synthesized sitar/tanpura loop.
- **Gallery:** drop photos into `assets/` and list them in `CONFIG.gallery`.
- **Regenerate stand-ins:** `python3 tools/gen_assets.py` and `python3 tools/gen_music.py` (needs Pillow, numpy, ffmpeg).
