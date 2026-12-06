# The page behind the cards

In the light theme, the page of every poster is `#eeeeee`, 93% white, not white. The number is riemann-diagrams',
carried over with the drawing library by way of grh-lean-diagrams, and this document records what it is, why it
was kept, and how it measures on this set.

## Why not white, and where the number comes from

A poster is cards on a page. With a white page, the cards' white interiors and the page are the same colour, and
only the borders say where a card ends. riemann-diagrams adopted the rule that the page should match the mean
luminance of what sits on it, measured it on its own R2 on 2026.11.22 with `tools/measure-page.py`, and got
`#eeeeee`; its `diagrams/PAGE.md` has the method in full. In short: the poster is rendered twice, once as it is
and once with its page rectangle painted magenta as a mask, and the relative luminance of the pixels that are not
page is averaged and converted back to an sRGB grey.

## The same measurement here

Made on 2026.12.06 on the three posters of this set, each rendered at its own size, 3400 pixels wide:

| | R1 | R2 | R3 |
|---|---|---|---|
| Pixels | 3400 × 2658 | 3400 × 2670 | 3400 × 5500 |
| Page background | 43.3% of the pixels | 36.6% | 34.7% |
| Content | 56.7% | 63.4% | 65.3% |
| Mean relative luminance of the content | 0.8082 | 0.8334 | 0.8460 |
| As an sRGB grey | 232.2, 91.0% white, `#e8e8e8` | 235.3, 92.3% white, `#ebebeb` | 236.9, 92.9% white, `#ededed` |
| Mean sRGB value of the content, for comparison | 226.3, 88.7% white | 230.8, 90.5% white | 233.2, 91.5% white |

R2 and R3 are within three levels of `#eeeeee`. R1 is six levels darker: its band of the four papers is tinted
cards with little white in them. That is more than the step or two riemann-diagrams' document expects between
posters, and the page stays `#eeeeee` all the same: one number for the three sets of posters, which share a
library and a palette. The dark theme is as the library had it (`#12151b` behind panels of `#1a1e26`).

These renders were made with Chromium, which reads the embedded fonts, and not with `tools/measure-page.py`,
which needs `rsvg-convert`: the machine the posters were first built on did not have it. The arithmetic is the
script's. The script was not run on this set.

## Measuring again

```bash
uv run --no-project --with pillow python tools/measure-page.py diagrams/R2-tree-2026.12.06.svg
```

The script needs `rsvg-convert` on the path. The token is `page` in `BASE`, `diagrams/src/lib.py`.
