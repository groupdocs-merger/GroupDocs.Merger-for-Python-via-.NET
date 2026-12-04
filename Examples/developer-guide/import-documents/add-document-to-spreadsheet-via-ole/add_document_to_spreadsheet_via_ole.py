from groupdocs.merger import Merger
from groupdocs.merger.domain.options import OleSpreadsheetOptions

def add_document_to_spreadsheet_via_ole():
    # Embed the PDF file on worksheet 2, with its top left corner in cell C3
    page_number = 2
    ole_options = OleSpreadsheetOptions("./embedded.pdf", page_number)
    ole_options.row_index = 2
    ole_options.column_index = 2

    with Merger("./input.xlsx") as merger:
        merger.import_document(ole_options)
        merger.save("./output.xlsx")

if __name__ == "__main__":
    add_document_to_spreadsheet_via_ole()