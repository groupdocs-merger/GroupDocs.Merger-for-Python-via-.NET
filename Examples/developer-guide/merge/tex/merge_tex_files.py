from groupdocs.merger import Merger

def merge_tex_files():
    # Load the first TEX file
    with Merger("./input.tex") as merger:
        # Append the second TEX file
        merger.join("./input2.tex")
        # Save the merged document
        merger.save("./output.tex")

if __name__ == "__main__":
    merge_tex_files()