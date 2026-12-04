from groupdocs.merger import Merger

def merge_archives_to_zip():
    with Merger("./sample1.zip") as merger:
        merger.join("./sample2.zip")
        merger.join("./sample3.zip")
        merger.save("./merged.zip")

if __name__ == "__main__":
    merge_archives_to_zip()