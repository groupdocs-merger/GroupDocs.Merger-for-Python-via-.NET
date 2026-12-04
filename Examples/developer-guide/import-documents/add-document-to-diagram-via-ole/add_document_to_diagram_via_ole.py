from groupdocs.merger import Merger
from groupdocs.merger.domain.options import OleDiagramOptions

def add_document_to_diagram_via_ole():
    # Embed the presentation on page 2 of the diagram, in a 2 x 1 inch shape centred at (1, 1) inch
    page_number = 2
    ole_options = OleDiagramOptions("./embedded.pptx", page_number)
    ole_options.x = 1
    ole_options.y = 1
    ole_options.width = 2
    ole_options.height = 1

    with Merger("./input.vsdx") as merger:
        merger.import_document(ole_options)
        merger.save("./output.vsdx")

if __name__ == "__main__":
    add_document_to_diagram_via_ole()