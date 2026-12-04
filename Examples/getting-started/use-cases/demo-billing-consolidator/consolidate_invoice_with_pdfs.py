from groupdocs.merger import Merger

def consolidate_invoice_with_pdfs():
    invoice = "./documents/invoice.pdf"
    attachments = [
        "./documents/delivery-note.pdf",
        "./documents/service-report.pdf",
    ]
    # Open the lead invoice, then append each attachment in order
    with Merger(invoice) as merger:
        for path in attachments:
            merger.join(path)
        merger.save("./billing-basic.pdf")

if __name__ == "__main__":
    consolidate_invoice_with_pdfs()