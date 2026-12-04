from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import ImageJoinOptions, ImageJoinMode

def merge_png_images_horizontally():
    with Merger("./sample1.png") as merger:
        image_join_options = ImageJoinOptions(FileType.PNG, ImageJoinMode.HORIZONTAL)
        merger.join("./sample2.png", image_join_options)
        merger.join("./sample3.png", image_join_options)
        merger.save("./merged.png")

if __name__ == "__main__":
    merge_png_images_horizontally()