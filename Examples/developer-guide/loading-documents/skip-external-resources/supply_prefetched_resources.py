from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import LoadOptions

# The folder on docs.groupdocs.com that the two pages link
SITE = "https://docs.groupdocs.com/merger/net/_sample_files/developer-guide/loading/skip-external-resources/"

class PrefetchedResourceHandler:
    def __init__(self, prefetched):
        self._prefetched = prefetched

    def on_loading(self, args):
        content = self._prefetched.get(args.uri)
        if content is not None:
            args.data = content
            args.skipped = False
        print("{}: {}".format("skipped" if args.skipped else "loaded", args.uri))

def supply_prefetched_resources():
    # The resources, downloaded and verified beforehand, by the URL the pages reference
    prefetched = {}
    for name in ("assets/portal.css", "assets/logo.png", "assets/holiday-hours.jpg"):
        with open("./" + name, "rb") as f:
            prefetched[SITE + name] = f.read()

    load_options = LoadOptions(FileType.HTML)
    load_options.external_resource_handler = PrefetchedResourceHandler(prefetched)

    with Merger("./input.html", load_options) as merger:
        merger.join("./input2.html")
        merger.save("./output.html")

if __name__ == "__main__":
    supply_prefetched_resources()