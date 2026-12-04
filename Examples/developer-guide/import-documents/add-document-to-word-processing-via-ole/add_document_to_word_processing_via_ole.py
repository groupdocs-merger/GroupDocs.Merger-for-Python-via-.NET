from groupdocs.merger import Merger
from groupdocs.merger.domain.options import OleWordProcessingOptions

def add_document_to_word_processing_via_ole():
    with Merger("./input.docx") as merger:
        # Embed the PDF file on page 2 of the document
        page_number = 2
        ole_options = OleWordProcessingOptions("./embedded.pdf", page_number)
        ole_options.width = 300
        ole_options.height = 300

        merger.import_document(ole_options)
        merger.save("./output.docx")

if __name__ == "__main__":
    add_document_to_word_processing_via_ole()