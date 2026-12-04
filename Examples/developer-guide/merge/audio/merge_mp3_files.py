from groupdocs.merger import Merger

def merge_mp3_files():
    # Load the first MP3 file
    with Merger("./input.mp3") as merger:
        # Append the second MP3 file
        merger.join("./input2.mp3")
        # Save the merged audio
        merger.save("./output.mp3")

if __name__ == "__main__":
    merge_mp3_files()