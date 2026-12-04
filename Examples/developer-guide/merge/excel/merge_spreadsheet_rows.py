from groupdocs.merger import Merger
from groupdocs.merger.domain.options import SpreadsheetJoinMode, SpreadsheetJoinOptions

def merge_spreadsheet_rows():
    # Load the first spreadsheet
    with Merger("./january.xlsx") as merger:
        # Append rows instead of adding worksheets, and skip the header row of each joined file
        join_options = SpreadsheetJoinOptions()
        join_options.mode = SpreadsheetJoinMode.ROWS
        join_options.skip_rows = 1
        merger.join("./february.xlsx", join_options)
        merger.join("./march.xlsx", join_options)
        # Save the merged spreadsheet
        merger.save("./q1.xlsx")

if __name__ == "__main__":
    merge_spreadsheet_rows()