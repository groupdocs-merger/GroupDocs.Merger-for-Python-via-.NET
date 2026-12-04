from groupdocs.merger import Merger
from groupdocs.merger.domain.options import OlePresentationOptions

def add_document_to_presentation_via_ole():
    # Embed the PDF file on slide 2, near the slide's top left corner
    page_number = 2
    ole_options = OlePresentationOptions("./embedded.pdf", page_number)
    ole_options.x = 10
    ole_options.y = 10

    with Merger("./input.ppt") as merger:
        merger.import_document(ole_options)
        merger.save("./output.ppt")

if __name__ == "__main__":
    add_document_to_presentation_via_ole()