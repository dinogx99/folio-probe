# Folio Probe

Spot-check printed page numbers against physical page positions in a PDF.

## Quick start

Use Python 3.11+ in a fresh virtual environment. Run these commands from the project directory.

~~~sh
python -m pip install -r requirements.txt
python main.py booklet.pdf
~~~

Try a three-page document with **Page 1 of 3**, **2 sur 3** and **Page 9** on the last line of each respective page. The first two match. The third is flagged for review.

The sampler checks the first, middle and final pages plus a few more in longer documents. It checks the outer three lines of extracted text and recognizes standalone labels, simple numbers and page totals.

Results are hints. PDF reading order can differ from page layout, and short pages can overlap both search areas. Scans, Roman numerals and numbering that starts after a cover need manual review. Files are opened for reading only.
