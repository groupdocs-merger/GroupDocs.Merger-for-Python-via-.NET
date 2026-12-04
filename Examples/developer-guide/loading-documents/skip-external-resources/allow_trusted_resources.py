from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import LoadOptions

def allow_trusted_resources():
    load_options = LoadOptions(FileType.HTML)
    # Load what is under this folder; every other external resource stays denied
    load_options.whitelisted_resources = [
        "https://docs.groupdocs.com/merger/net/_sample_files/developer-guide/loading/skip-external-resources/assets/"
    ]

    with Merger("./input.html", load_options) as merger:
        merger.join("./input2.html")
        merger.save("./output.html")

if __name__ == "__main__":
    allow_trusted_resources()