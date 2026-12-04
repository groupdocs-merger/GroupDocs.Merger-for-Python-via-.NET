from groupdocs.merger import Merger

def merge_pages_in_order_as_range():
    with Merger("./input.docx") as merger:
        merger.join("./input2.docx")

        page_builder = merger.create_page_builder()
        first = page_builder.documents[0]
        second = page_builder.documents[1]
        # Append the pages in the order they are listed
        page_builder.add_page_range([
            first.pages[0],   # page 1 of the first document
            second.pages[2],  # page 3 of the second document
            first.pages[1],   # page 2 of the first document
            second.pages[1],  # page 2 of the second document
            second.pages[0],  # page 1 of the second document
            first.pages[2],   # page 3 of the first document
        ])

        merger.apply_page_builder(page_builder)
        merger.save("./output.docx")

if __name__ == "__main__":
    merge_pages_in_order_as_range()