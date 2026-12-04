from groupdocs.merger import Merger
from groupdocs.merger.domain.options import PdfAttachmentOptions

def add_attachment_to_pdf_document():
    with Merger("./input.pdf") as merger:
        # Attach the presentation to the PDF document
        attachment_options = PdfAttachmentOptions("./attachment.ppt")
        merger.import_document(attachment_options)
        merger.save("./output.pdf")

if __name__ == "__main__":
    add_attachment_to_pdf_document()