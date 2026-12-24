import argparse
import re
from pypdf import PdfReader


def inspect_pages(path):
    pdf = PdfReader(path)
    total_pages = len(pdf.pages)
    if not total_pages:
        return {}
    # Common page number patterns with word boundaries
    patterns = [
        (r'\bpage\s*(\d+)\s*(?:of|/|sur|\|)\s*(\d+)\b', 'format'),  # Page X of Y, Page X/Y, Page X sur Y
        (r'\b(\d+)\s*(?:of|/|sur|\|)\s*(\d+)\b', 'format'),         # X of Y, X/Y, X sur Y
        (r'\b(?:page|p\.?|pg\.?)\s*(\d+)\b', 'prefix'),             # Page X, P. X, Pg. X
        (r'^\s*(\d+)\s*$', 'simple'),                               # Just a number
        (r'-\s*(\d+)\s*-', 'centered'),                             # -X- centered
        (r'[\|\-]\s*(\d+)\s*[\|\-]', 'bordered')                    # |X| or -X-
    ]

    # Sample more pages for larger documents
    pages_to_check = min(max(3, total_pages // 10), 10)  # Check 3-10 pages
    pages_to_sample = sorted(set([
        0,                                          # First page
        total_pages // 2,                          # Middle page
        total_pages - 1,                           # Last page
        *(range(1, min(total_pages, pages_to_check - 2)))           # Some pages in between
    ]))

    found_numbers = {}  # {page_idx: {location: number}}

    for page_idx in pages_to_sample:
        page = pdf.pages[page_idx]
        text = (page.extract_text() or '').lower()
        lines = text.split('\n')

        # Check both header (first few lines) and footer (last few lines)
        areas_to_check = {
            'header': lines[:3] if len(lines) > 3 else lines,
            'footer': lines[-3:] if len(lines) > 3 else lines
        }

        for area, area_lines in areas_to_check.items():
            for line in area_lines:
                line = line.strip()

                for pattern, pattern_type in patterns:
                    match = re.fullmatch(pattern, line)
                    if match:
                        if pattern_type == 'format':
                            current = int(match.group(1))
                            total = int(match.group(2))
                            if total == total_pages and current == page_idx + 1:
                                found_numbers[page_idx] = {'location': area, 'number': current}
                            break
                        elif int(match.group(1)) == page_idx + 1:
                            found_numbers[page_idx] = {"location": area, "number": page_idx + 1}
                            break
    return {i+1: found_numbers.get(i) for i in pages_to_sample}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check PDF page labels")
    parser.add_argument("pdf")
    args = parser.parse_args()
    for page, match in inspect_pages(args.pdf).items():
        print(page, match["location"] if match else "no matching label")
