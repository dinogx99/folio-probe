# <img src="assets/readme/icon.svg" width="36" alt="Folio Probe icon"> Folio Probe

Check whether printed page labels agree with their positions in a PDF. Folio Probe samples the document without editing it.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/hero.svg">
  <img src="assets/readme/hero.gif" width="100%" alt="The third PDF page is marked for review because it reads Page 9.">
</picture>

## A three-page spot check

| Physical page | Printed label | Expected result |
| --- | --- | --- |
| 1 | Page 1 of 3 | Match |
| 2 | 2 sur 3 | Match |
| 3 | Page 9 | Review |

## Inspect a booklet

Use a Python 3.11+ virtual environment. From the repository folder, run

~~~sh
python -m pip install -r requirements.txt
python main.py booklet.pdf
~~~

The terminal prints the sampled page number and a location, or `no matching label`. Start with those flagged pages.

**How sampling works** · The first, middle and final pages are checked, plus additional pages in longer files. The first and last three extracted lines are searched for standalone labels, bare numbers and page totals.

**When to check manually** · Short pages can overlap both search areas. Reading order may differ from layout. Scans, Roman numerals and numbering that begins after a cover need a visual check.

[Static banner](assets/readme/hero.svg)
