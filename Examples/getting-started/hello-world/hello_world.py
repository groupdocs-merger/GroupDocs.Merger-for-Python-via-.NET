from groupdocs.merger import Merger

def hello_world():
    # Open the first document, append the second one, and save the result
    with Merger("./input.pdf") as merger:
        merger.join("./input2.pdf")
        merger.save("./output.pdf")

    print("Documents merged successfully. Output saved to ./output.pdf.")

if __name__ == "__main__":
    hello_world()