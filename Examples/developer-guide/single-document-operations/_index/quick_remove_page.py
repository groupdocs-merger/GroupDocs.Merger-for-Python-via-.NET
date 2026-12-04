from groupdocs.merger import Merger
from groupdocs.merger.domain.options import RemoveOptions

def quick_remove_page():
    # Load the source document
    with Merger("./input.pdf") as merger:
        # Remove page 2
        merger.remove_pages(RemoveOptions([2]))
        # Save the modified document
        merger.save("./output.pdf")

if __name__ == "__main__":
    quick_remove_page()