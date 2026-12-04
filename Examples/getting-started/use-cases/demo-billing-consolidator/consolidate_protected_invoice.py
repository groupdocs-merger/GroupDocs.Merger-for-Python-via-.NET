import io

from groupdocs.merger import Merger
from groupdocs.merger.domain.options import LoadOptions, AddPasswordOptions

def consolidate_protected_invoice():
    invoice = "./documents/invoice-protected.pdf"
    attachments = ["./documents/delivery-note.pdf"]

    # Open the protected invoice with its password and join the attachments in memory
    buffer = io.BytesIO()
    with Merger(invoice, LoadOptions("Inv$2024")) as merger:
        for path in attachments:
            merger.join(path)
        merger.save(buffer)

    # Protect the bundle with a password of its own
    buffer.seek(0)
    with Merger(buffer) as merger:
        merger.add_password(AddPasswordOptions("Bill$2024"))
        merger.save("./billing-protected.pdf")

if __name__ == "__main__":
    consolidate_protected_invoice()