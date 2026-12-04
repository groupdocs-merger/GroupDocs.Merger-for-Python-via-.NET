from groupdocs.merger import Merger

# Merge two documents into one
with Merger("document1.docx") as merger:
    merger.join("document2.docx")
    merger.save("merged.docx")