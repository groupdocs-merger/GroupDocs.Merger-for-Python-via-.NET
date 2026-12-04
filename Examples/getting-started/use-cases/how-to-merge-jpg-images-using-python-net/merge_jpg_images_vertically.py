from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import ImageJoinOptions, ImageJoinMode

def merge_jpg_images_vertically():
    with Merger("./sample1.jpg") as merger:
        image_join_options = ImageJoinOptions(FileType.JPEG, ImageJoinMode.VERTICAL)
        merger.join("./sample2.jpg", image_join_options)
        merger.join("./sample3.jpg", image_join_options)
        merger.save("./merged.jpg")

if __name__ == "__main__":
    merge_jpg_images_vertically()