from urllib.parse import urlsplit

from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import LoadOptions

class TrustedJpegHandler:
    def on_loading(self, args):
        try:
            uri = urlsplit(args.uri)
        except ValueError:
            return  # not a URL: keep the decision made so far
        if (uri.scheme == "https"
                and (uri.hostname or "") == "docs.groupdocs.com"
                and uri.path.lower().endswith((".jpg", ".jpeg"))):
            args.skipped = False

def allow_jpeg_images_by_handler():
    load_options = LoadOptions(FileType.HTML)
    load_options.external_resource_handler = TrustedJpegHandler()

    with Merger("./input.html", load_options) as merger:
        merger.join("./input2.html")
        merger.save("./output.html")

if __name__ == "__main__":
    allow_jpeg_images_by_handler()