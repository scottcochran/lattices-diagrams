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

Made on 2026.12.06 on the first three posters of this set, each rendered at its own size, 3400 pixels wide:

| | R1 | R2 | R3 |
|---|---|---|---|
| Pixels | 3400 × 2658 | 3400 × 2670 | 3400 × 5500 |
| Page background | 43.3% of the pixels | 36.6% | 34.7% |
| Content | 56.7% | 63.4% | 65.3% |
| Mean relative luminance of the content | 0.8082 | 0.8334 | 0.8460 |
| As an sRGB grey | 232.2, 91.0% white, `#e8e8e8` | 235.3, 92.3% white, `#ebebeb` | 236.9, 92.9% white, `#ededed` |
| Mean sRGB value of the content, for comparison | 226.3, 88.7% white | 230.8, 90.5% white | 233.2, 91.5% white |

And on the three posters of Phase 1b, the same day and the same way:

| | F1 | F2 | T1 |
|---|---|---|---|
| Pixels | 3400 × 2668 | 3400 × 5462 | 3400 × 5485 |
| Page background | 51.7% of the pixels | 31.0% | 40.8% |
| Content | 48.3% | 69.0% | 59.2% |
| Mean relative luminance of the content | 0.8073 | 0.8103 | 0.8223 |
| As an sRGB grey | 232.0, 91.0% white, `#e8e8e8` | 232.4, 91.1% white, `#e8e8e8` | 233.9, 91.7% white, `#eaeaea` |
| Mean sRGB value of the content, for comparison | 228.5, 89.6% white | 231.1, 90.6% white | 231.5, 90.8% white |

F1 and T1 are tinted cards, F2 a table whose every row is tinted; the three are four to six levels darker than
`#eeeeee`, as R1 is.

And on the eight posters of Phase 4, the same day and the same way:

| | R4 | R5 | R6 | R7 | R8 | R9 | F3 | F4 |
|---|---|---|---|---|---|---|---|---|
| Pixels | 3400 × 11602 | 3400 × 11855 | 3400 × 6836 | 3400 × 8262 | 3400 × 12623 | 3400 × 4818 | 3400 × 5926 | 3400 × 5671 |
| Page background | 30.5% of the pixels | 32.1% | 25.7% | 28.7% | 14.7% | 28.6% | 22.9% | 24.4% |
| Content | 69.5% | 67.9% | 74.3% | 71.3% | 85.3% | 71.4% | 77.1% | 75.6% |
| Mean relative luminance of the content | 0.8579 | 0.8510 | 0.8184 | 0.8297 | 0.8261 | 0.8135 | 0.8083 | 0.8149 |
| As an sRGB grey | 238.4, 93.5% white, `#eeeeee` | 237.5, 93.1% white, `#eeeeee` | 233.4, 91.5% white, `#e9e9e9` | 234.9, 92.1% white, `#ebebeb` | 234.4, 91.9% white, `#eaeaea` | 232.8, 91.3% white, `#e9e9e9` | 232.2, 91.0% white, `#e8e8e8` | 233.0, 91.4% white, `#e9e9e9` |
| Mean sRGB value of the content, for comparison | 234.2, 91.8% white | 232.6, 91.2% white | 231.2, 90.7% white | 230.8, 90.5% white | 232.4, 91.1% white | 228.3, 89.5% white | 228.0, 89.4% white | 229.3, 89.9% white |

R4 and R5, drawn as R3 is, are at `#eeeeee`. R5 was measured again when a table of it lost a line (Phase 4d): it
was 0.8507 and `#ededed` at 3400 × 11874, and the grey is 237.5 both times. R6 is a tinted table for nearly half
of its height and is five levels darker, as F2 is. R7, two tinted tables under 14 cards, is three levels darker, and R8, tinted tables for nine tenths of its
height, four. R9, 36 cards and a tinted table, is five. F3, four tinted tables under five cards, is six, and F4, 22 cards over three tinted tables, five.

And on the two posters of Phase 5, the same day and the same way:

| | F5 | F6 |
|---|---|---|
| Pixels | 3400 × 4768 | 3400 × 4570 |
| Page background | 39.8% of the pixels | 42.5% |
| Content | 60.2% | 57.5% |
| Mean relative luminance of the content | 0.8410 | 0.7232 |
| As an sRGB grey | 236.3, 92.7% white, `#ececec` | 221.0, 86.7% white, `#dddddd` |
| Mean sRGB value of the content, for comparison | 230.5, 90.4% white | 211.8, 83.1% white |

F5 is cards and tables with white interiors, two levels darker than `#eeeeee`. F6 is seventeen levels darker,
the darkest of the set: its content is bars in the families' colours, 34 of them cut by family across their
whole width, and three tinted tables. grh-lean-diagrams' `PAGE.md` has no measure of its poster of the same kind
to set beside it.

And on the two posters of Phase 6, on 2026.12.07, the same way:

| | F7 | T2 |
|---|---|---|
| Pixels | 3400 × 3660 | 3400 × 10155 |
| Page background | 47.6% of the pixels | 35.6% |
| Content | 52.4% | 64.4% |
| Mean relative luminance of the content | 0.8298 | 0.8638 |
| As an sRGB grey | 234.9, 92.1% white, `#ebebeb` | 239.1, 93.8% white, `#efefef` |
| Mean sRGB value of the content, for comparison | 228.8, 89.7% white | 235.0, 92.2% white |

F7, tables with four cards, is three levels darker than `#eeeeee`. T2, 117 cards with a white panel each, is
one level lighter, the lightest of the set.

R2 and R3 are within three levels of `#eeeeee`. R1 is six levels darker: its band of the four papers is tinted
cards with little white in them. That is more than the step or two riemann-diagrams' document expects between
posters, and the page stays `#eeeeee` all the same: one number for the three sets of posters, which share a
library and a palette. With nine of the eighteen posters here at `#e8` to `#ea`, three at `#eb` and one at `#dd`, a page a few levels darker would
match this set better; that is a change to weigh across the three repositories, and it was not made. The dark theme is as the library had it (`#12151b` behind panels of `#1a1e26`).

These renders were made with Chromium, which reads the embedded fonts, and not with `tools/measure-page.py`,
which needs `rsvg-convert`: the machine the posters were first built on did not have it. The arithmetic is the
script's. The script was not run on this set.

## Measuring again

```bash
uv run --no-project --with pillow python tools/measure-page.py diagrams/R2-tree-2026.12.06.svg
```

The script needs `rsvg-convert` on the path. The token is `page` in `BASE`, `diagrams/src/lib.py`.
