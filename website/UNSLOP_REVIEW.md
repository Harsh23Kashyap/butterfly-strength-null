# Unslop review

Reviewed against Unslop's signs list (Damir Sokolovsky, CC BY 4.0, commit 620163e) from three QA screenshots: desktop-home.png, phone-text-250.png and tablet-text-200.png (the two enlarged-text views were read as crops of the top and middle of each page).

## Direction

- Product: a study page that re-measures one localization factor, r_s, on a movie-rating stream and compares it with a shuffled pairing.
- Character: exact, patient, a little warm.
- World: a cinema box office; each butterfly is two viewers who rated the same two films.
- Moment: the snapshot stub, a perforated card with one snapshot's counts and factors.
- Signature: the butterfly glyph, two viewer dots and two film squares joined by four edges.

## Audit by group

- Surfaces and color: one warm neutral ramp, one accent (#ea002e) used for the glyph, the selected snapshot and the primary action outline. No hue gradients, glows, blobs or glass. The stub's side notches use two radial cutouts in the page color, not a color wash. No sign found.
- Type: headings at weight 400 to 500, sentence case, no tracked uppercase labels, tabular mono figures. No sign found.
- Icons: no emoji; one glyph, one size per context, in the accent. No sign found.
- Spacing: values on a 4px grid; one gap for list rows and one padding for cards. No sign found.
- Copy: no exclamation marks, no hype words; each number carries its denominator. One sentence that described the page rather than the subject ("Each claim below names its own setting") was removed in the humanizer pass.
- Components: one chart with one highlighted mark (the selected snapshot) and neutral null ticks. No badges or pills. No sign found.
- Hero: asymmetric split, one action. No pill badge, no social proof. No sign found.
- Motion: one user-started, finite step-through with a pause button, hidden under reduced motion. No sign found.

## Found and fixed

1. Automatic hyphenation split words such as "butterflies" and "rating" across lines at 250 percent text; turned off for paragraphs, list items and values.
2. The evidence stub set the counting-unit value in the mono figure face; it now uses the text face, since it is a phrase, not a number.
3. Section headings were flex rows, so at 250 percent text the word "MovieLens" could not wrap past the glyph and pushed the page 23 px wider than the phone viewport; headings are now block text with an inline glyph.
4. The loading line was hidden by shrinking it to 1 px, which the QA read as text squeezed into a narrow column; it is now removed from layout once data loads, and the main area reserves the viewport height so the reveal does not shift the footer (Lighthouse CLS had been 0.94 on mobile).

## Template-look check

The page avoids the grey-page, Inter, single-button default: warm paper ramp, Hoefler Text with Avenir Next, a ticket-red accent taken from the box-office world, and a layout chosen for the snapshot bench.
