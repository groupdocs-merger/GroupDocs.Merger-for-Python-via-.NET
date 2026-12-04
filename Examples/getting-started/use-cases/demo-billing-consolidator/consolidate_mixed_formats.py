from groupdocs.merger import Merger

def consolidate_mixed_formats():
    invoice = "./documents/invoice.pdf"
    attachments = [
        "./documents/receipt.jpg",
        "./documents/warranty.docx",
        "./documents/terms.pdf",
    ]
    with Merger(invoice) as merger:
        for path in attachments:
            # The JPG and the DOCX become PDF pages as they are joined
            merger.join(path)
        merger.save("./billing-mixed-format.pdf")

if __name__ == "__main__":
    consolidate_mixed_formats()