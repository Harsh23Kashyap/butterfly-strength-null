# UI spec: streaming butterflies and their strength pairing

## Audience and job

A database or graph-streams researcher who knows the paper's area and has five minutes. The job: see what the paper set out to measure, how r_s works in plain terms, what our reimplementation reproduced and where it differed, and then pick one held-out snapshot and check its numbers against a shuffled baseline.

## Direction

- Product: a study page that re-measures one localization factor (r_s) on a movie-rating stream and compares it with a shuffled pairing.
- Character: exact, patient, a little warm.
- World: a cinema box office. MovieLens is a stream of viewers rating films; each butterfly is two viewers who both rated the same two films. Ticket stubs, perforations, a printed seat row.
- Moment: the snapshot stub on the first screen and in the bench, a perforated ticket that carries one snapshot's edges, butterflies, observed r_s and null mean.
- Signature: a butterfly glyph, two viewer dots on top and two film squares below joined by four edges. It marks each section heading and is the observed marker in the chart.

## Type pairing

System stacks only, no web fonts. Hoefler Text (fallback Georgia, serif) for headings at weight 400 to 500; Avenir Next (fallback Helvetica Neue, system sans) for text and controls; SF Mono (fallback ui-monospace, Menlo) for figures, snapshot sizes and seeds, with tabular figures.

## Palette with contrast

Neutral ramp tinted warm toward paper and ticket card. Accent is ticket red #ea002e, used for the observed marker, the selected snapshot and the primary button outline. Text in accent on light paper uses the darker #b30024. All pairs are in palette.json and checked with `prt contrast`.

- Light: page #faf7f2, raised #ffffff, text #1d1a17, secondary #4a443d, muted #5f5850, hairline rgba(29,26,23,0.1).
- Dark: page #17140f, raised #211d17, text #f3eee6, secondary #cfc6b8, muted #b3a998, accent ink #ff6b7d.

## Spacing

4px grid. Section gap 64, group gap 24, inside-group gap 8 to 12. Cards pad 20. Page edge 24 on phone, 40 on desktop. Measure 68ch for paragraphs.

## Layout archetype

Ticket-stub split. First screen: left column with the question, the paper's reported band, our null comparison with its denominator and the one action (open the bench); right column with one saved snapshot stub. Then the paper half beside our half, each under a heading that names its own setting. Then one measured chart (observed r_s and null mean with null spread over the 10 held-out snapshots). Then the snapshot bench. Then closed disclosures for methods, limits, evidence and sources.

## Signature visualisation

The chart plots observed r_s (butterfly glyph in accent) against the null mean (neutral tick with a band of plus or minus 2 null sd) for each held-out snapshot, x by snapshot size in bursts. It is drawn in SVG from data.json and wrapped in a named scroll region.

## Control states

Snapshot list: radio-like buttons with `aria-pressed`, selected row gets the accent left rule and stronger text. Compare picker: a `select` of the other snapshots plus a unit toggle (edge unit, per-butterfly unit). Buttons: default hairline, hover a surface step, focus a 3px ring in text color, disabled muted. Export button writes a JSON stub with provenance.

## Motion

One user-started step-through ("Step through snapshots") that walks the 10 snapshots at 900 ms each, then stops. Pause button, stops on a hidden tab, and the play control is hidden under reduced motion, where the last snapshot is shown at once. No other animation.

## Copy tone

Plain, specific, sentence case, no exclamation marks. Numbers carry denominators. The differing r_s band sits in the study section and is framed as a difference in setup. Only MovieLens ids and counts appear; no personal text is shown, so no redaction is needed.

## References used

1. Unslop by Damir Sokolovsky (signs.md): removed glows, gradients, uppercase labels; one accent used for one meaning.
2. Printed cinema ticket stubs: perforated edge and the stub layout for the saved snapshot.
3. The paper's Figure 4 (r_s over snapshots): a per-snapshot series is the honest form, so the chart is a dot series, not a summary bar.
4. Tufte's dot-dash plots: null spread as a thin band behind each dot instead of error-bar caps.
