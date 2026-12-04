from groupdocs.merger import Merger
from groupdocs.merger.domain.options import ExtractOptions

def extract_pages_by_numbers():
    # Load the source PDF document
    with Merger("./input.pdf") as merger:
        # Extract pages 1 and 4 into a new document
        merger.extract_pages(ExtractOptions([1, 4]))
        # Save the document that contains only the extracted pages
        merger.save("./extracted_pages.pdf")

if __name__ == "__main__":
    extract_pages_by_numbers()