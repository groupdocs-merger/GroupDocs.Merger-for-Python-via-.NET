from groupdocs.merger import Merger
from groupdocs.merger.domain import FileType
from groupdocs.merger.domain.options import ImageJoinOptions, ImageJoinMode

def merge_image_documents():
    # Load the first image as the merge base
    with Merger("./input.jpg") as merger:
        # Configure join options: output as JPEG, stack images vertically
        image_join_options = ImageJoinOptions(FileType.JPEG, ImageJoinMode.VERTICAL)
        # Append the second image with the join options applied
        merger.join("./input2.jpg", image_join_options)
        # Save the combined image
        merger.save("./output.jpg")

if __name__ == "__main__":
    merge_image_documents()