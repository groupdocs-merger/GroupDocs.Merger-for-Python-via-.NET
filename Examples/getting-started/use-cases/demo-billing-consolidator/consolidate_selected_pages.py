from groupdocs.merger import Merger
from groupdocs.merger.domain.options import PageJoinOptions

def consolidate_selected_pages():
    invoice = "./documents/invoice.pdf"
    # (file path, first page, last page), pages numbered from 1
    page_picks = [
        ("./documents/delivery-note.pdf", 1, 1),  # the delivered lines, without the driver's checklist
        ("./documents/terms.pdf", 3, 3),          # only page 3 of the terms
    ]
    with Merger(invoice) as merger:
        for path, first, last in page_picks:
            merger.join(path, PageJoinOptions(first, last))
        merger.save("./billing-selective-pages.pdf")

if __name__ == "__main__":
    consolidate_selected_pages()