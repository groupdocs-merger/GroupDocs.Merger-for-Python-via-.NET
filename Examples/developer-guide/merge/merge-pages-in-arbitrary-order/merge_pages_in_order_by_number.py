from groupdocs.merger import Merger
from groupdocs.merger.domain.options import PageBuilderOptions

def merge_pages_in_order_by_number():
    with Merger("./input.docx") as merger:
        merger.join("./input2.docx")

        # Do not load the documents' information: the pages are named by number
        page_builder_options = PageBuilderOptions()
        page_builder_options.load_document_info = False
        page_builder = merger.create_page_builder(page_builder_options)

        # add_page(document index, page number): document 0 is the one the Merger opened
        page_builder.add_page(0, 1)  # page 1 of the first document
        page_builder.add_page(1, 3)  # page 3 of the second document
        page_builder.add_page(0, 2)  # page 2 of the first document
        page_builder.add_page(1, 2)  # page 2 of the second document
        page_builder.add_page(1, 1)  # page 1 of the second document
        page_builder.add_page(0, 3)  # page 3 of the first document

        merger.apply_page_builder(page_builder)
        merger.save("./output.docx")

if __name__ == "__main__":
    merge_pages_in_order_by_number()