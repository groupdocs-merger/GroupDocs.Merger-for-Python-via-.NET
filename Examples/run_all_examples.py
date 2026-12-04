import os
import sys
import traceback
import subprocess

# Use UTF-8 for stdout on Windows to avoid encoding errors when printing
# output that contains special Unicode characters
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Console output colors
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

def print_intro():
    intro_text = """
=================================================================
Welcome to the GroupDocs.Merger for Python via .NET Examples!
=================================================================

This script runs a series of examples showcasing how to merge, split, and reorganize documents with GroupDocs.Merger for Python via .NET.
Each example demonstrates different use cases and functionalities such as:

- Merging documents, page ranges, images, and archives.
- Splitting documents by page list or interval, and splitting text by lines.
- Extracting, removing, swapping, moving, and rotating pages; changing orientation.
- Adding, changing, and removing document passwords.
- Reading document info: format, page count, size, and per-page dimensions.
- Rendering page previews to PNG, JPEG, and BMP.
- Setting and managing licenses.

Enjoy exploring the GroupDocs API!

=======================================================
"""
    print(intro_text)

def announce_license():
    """Report whether GROUPDOCS_LIC_PATH points at a usable license file."""
    license_path = os.environ.get("GROUPDOCS_LIC_PATH")
    if license_path and os.path.exists(license_path):
        print(GREEN + "License available at: " + license_path + RESET + "\n")
    else:
        print(YELLOW + "No license file found. Running in evaluation mode." + RESET + "\n")

def run_example(base_dir, example_path):
    """Run a single example as a subprocess via the _run_example.py wrapper.

    A fresh subprocess per example resets the evaluation build's documents-per-
    process budget; the wrapper applies the license and makes evaluation-mode and
    missing-font errors non-fatal so the suite stays green unlicensed."""
    full_path = os.path.join(base_dir, example_path)
    example_dir = os.path.dirname(full_path)
    wrapper = os.path.join(base_dir, "_run_example.py")
    result = subprocess.run(
        [sys.executable, wrapper, full_path], cwd=example_dir, env=os.environ.copy())
    if result.returncode != 0:
        raise RuntimeError("subprocess exited with code {}".format(result.returncode))

examples = [
    "getting-started/hello-world/hello_world.py",
    "getting-started/quick-start-guide/merge_two_documents.py",
    "getting-started/quick-start-guide/extract_pages_from_pdf.py",
    "getting-started/quick-start-guide/split_document_pages.py",
    "licensing/set_license_from_file.py",
    "licensing/set_license_from_stream.py",
    "licensing/set_metered_license.py",
    "getting-started/use-cases/how-to-merge-bmp-images-using-python-net/merge_bmp_images_vertically.py",
    "getting-started/use-cases/how-to-merge-jpg-images-using-python-net/merge_jpg_images_vertically.py",
    "getting-started/use-cases/how-to-merge-png-images-using-python-net/merge_png_images_horizontally.py",
    "getting-started/use-cases/how-to-merge-archives-to-zip-using-python-net/merge_archives_to_zip.py",
    "getting-started/use-cases/demo-billing-consolidator/consolidate_invoice_with_pdfs.py",
    "getting-started/use-cases/demo-billing-consolidator/consolidate_mixed_formats.py",
    "getting-started/use-cases/demo-billing-consolidator/consolidate_protected_invoice.py",
    "getting-started/use-cases/demo-billing-consolidator/consolidate_selected_pages.py",
    "developer-guide/get-supported-file-types/list_supported_file_types.py",
    "developer-guide/merge/html/merge_html_documents.py",
    "developer-guide/merge/images/merge_image_documents.py",
    "developer-guide/merge/pdf/merge_pdf_documents.py",
    "developer-guide/merge/pdf/merge_pdf_with_bookmarks.py",
    "developer-guide/get-document-information/read_document_info.py",
    "developer-guide/merge/word/merge_word_documents.py",
    "developer-guide/merge/word/merge_word_documents_continuous.py",
    "developer-guide/merge/powerpoint/merge_powerpoint_documents.py",
    "developer-guide/page-preview/generate_page_previews.py",
    "developer-guide/merge/excel/merge_excel_documents.py",
    "developer-guide/merge/excel/merge_spreadsheet_rows.py",
    "developer-guide/merge/text/merge_text_documents.py",
    "developer-guide/merge/archives/merge_archive_documents.py",
    "developer-guide/merge/epub/merge_epub_documents.py",
    "developer-guide/merge/audio/merge_mp3_files.py",
    "developer-guide/merge/tex/merge_tex_files.py",
    "developer-guide/merge/merge-pages-in-arbitrary-order/merge_pages_in_order_by_page.py",
    "developer-guide/merge/merge-pages-in-arbitrary-order/merge_pages_in_order_by_number.py",
    "developer-guide/merge/merge-pages-in-arbitrary-order/merge_pages_in_order_as_range.py",
    "developer-guide/single-document-operations/move-page/move_document_page.py",
    "developer-guide/single-document-operations/remove-pages/remove_document_pages.py",
    "developer-guide/single-document-operations/split-document/split_document.py",
    "developer-guide/single-document-operations/_index/quick_remove_page.py",
    "developer-guide/single-document-operations/split-text-file/split_text_file_by_lines.py",
    "developer-guide/single-document-operations/swap-pages/swap_document_pages.py",
    "developer-guide/single-document-operations/extract-pages/extract_pages_by_numbers.py",
    "developer-guide/single-document-operations/extract-pages/extract_pages_even_range.py",
    "developer-guide/single-document-operations/change-page-orientation/change_page_orientation.py",
    "developer-guide/single-document-operations/rotate-pages/rotate_document_pages.py",
    "developer-guide/import-documents/how-to-add-attachment-to-pdf-document/add_attachment_to_pdf_document.py",
    "developer-guide/import-documents/add-document-to-word-processing-via-ole/add_document_to_word_processing_via_ole.py",
    "developer-guide/import-documents/add-document-to-presentation-via-ole/add_document_to_presentation_via_ole.py",
    "developer-guide/import-documents/add-document-to-spreadsheet-via-ole/add_document_to_spreadsheet_via_ole.py",
    "developer-guide/import-documents/add-document-to-diagram-via-ole/add_document_to_diagram_via_ole.py",
    "developer-guide/security-operations/add-document-password/add_document_password.py",
    "developer-guide/security-operations/add-password-to-pdf-with-permissions/add_password_to_pdf_with_permissions.py",
    "developer-guide/security-operations/check-document-password-protection/check_document_password_protection.py",
    "developer-guide/security-operations/remove-document-password/remove_document_password.py",
    "developer-guide/security-operations/update-document-password/update_document_password.py",
    "developer-guide/loading-documents/load-from-local-disk/load_from_local_disk.py",
    "developer-guide/loading-documents/load-from-stream/load_from_stream.py",
    "developer-guide/loading-documents/load-password-protected/load_password_protected.py",
    "developer-guide/loading-documents/skip-external-resources/allow_trusted_resources.py",
    "developer-guide/loading-documents/skip-external-resources/allow_jpeg_images_by_handler.py",
    "developer-guide/loading-documents/skip-external-resources/supply_prefetched_resources.py",
    "developer-guide/loading-documents/skip-external-resources/load_all_external_resources.py",
    "_index/quick-example.py",
    "product-overview/merge_pdf_documents.py",
    "product-overview/merge_pdf_with_options.py",
]

print_intro()
announce_license()

base_dir = os.path.dirname(os.path.abspath(__file__))
passed = 0
failed = 0

for example in examples:
    print(YELLOW + "Running " + example + "..." + RESET)
    try:
        run_example(base_dir, example)
        print(GREEN + "Completed " + example + RESET + "\n")
        passed += 1
    except Exception as e:
        print(RED + "Error in {}: {}: {}".format(example, type(e).__name__, e) + RESET + "\n")
        failed += 1

print("\n{}Passed: {}{}  {}Failed: {}{}  Total: {}".format(GREEN, passed, RESET, RED, failed, RESET, passed + failed))

sys.exit(1 if failed else 0)
