from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import LoadOptions

def load_all_external_resources():
    # Only for documents you trust: every external resource loads
    load_options = LoadOptions(FileType.DOCX)
    load_options.skip_external_resources = False

    with Merger("./trusted-document.docx", load_options) as merger:
        merger.join("./trusted-document2.docx")
        merger.save("./output.docx")

if __name__ == "__main__":
    load_all_external_resources()