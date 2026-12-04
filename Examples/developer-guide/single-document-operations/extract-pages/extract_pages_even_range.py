from groupdocs.merger import Merger
from groupdocs.merger.domain.options import ExtractOptions, RangeMode

def extract_pages_even_range():
    # Load the source PDF document
    with Merger("./input.pdf") as merger:
        # Extract all even-numbered pages between pages 1 and 6 (i.e. pages 2, 4, 6)
        merger.extract_pages(ExtractOptions(
            start_number=1,
            end_number=6,
            mode=RangeMode.EVEN_PAGES,
        ))
        # Save the resulting document
        merger.save("./even_pages.pdf")

if __name__ == "__main__":
    extract_pages_even_range()