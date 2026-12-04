from groupdocs.merger import Merger

def merge_pages_in_order_by_page():
    with Merger("./input.docx") as merger:
        merger.join("./input2.docx")

        page_builder = merger.create_page_builder()
        first = page_builder.documents[0]   # the document the Merger opened
        second = page_builder.documents[1]  # the first document joined
        page_builder.add_page(first.pages[0])   # page 1 of the first document
        page_builder.add_page(second.pages[2])  # page 3 of the second document
        page_builder.add_page(first.pages[1])   # page 2 of the first document
        page_builder.add_page(second.pages[1])  # page 2 of the second document
        page_builder.add_page(second.pages[0])  # page 1 of the second document
        page_builder.add_page(first.pages[2])   # page 3 of the first document

        # Make the listed pages the document to save
        merger.apply_page_builder(page_builder)
        merger.save("./output.docx")

if __name__ == "__main__":
    merge_pages_in_order_by_page()