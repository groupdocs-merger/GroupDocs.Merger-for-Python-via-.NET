from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import ImageJoinOptions, ImageJoinMode

def merge_bmp_images_vertically():
    with Merger("./sample1.bmp") as merger:
        image_join_options = ImageJoinOptions(FileType.BMP, ImageJoinMode.VERTICAL)
        merger.join("./sample2.bmp", image_join_options)
        merger.join("./sample3.bmp", image_join_options)
        merger.save("./merged.bmp")

if __name__ == "__main__":
    merge_bmp_images_vertically()