# GroupDocs.Merger for Python via .NET - Code Examples

[![banner](https://raw.githubusercontent.com/groupdocs/groupdocs.github.io/master/img/banners/groupdocs-merger-python-net-banner.png)](https://releases.groupdocs.com/merger/python-net/)

[Product Page](https://products.groupdocs.com/merger/python-net/) | [Docs](https://docs.groupdocs.com/merger/python-net/) | [Demos](https://products.groupdocs.app/merger/family) | [API Reference](https://reference.groupdocs.com/merger/python-net/) | [Blog](https://blog.groupdocs.com/category/merger/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/merger) | [Temporary License](https://purchase.groupdocs.com/temporary-license)

[GroupDocs.Merger for Python via .NET](https://products.groupdocs.com/merger/python-net/) is a document-manipulation API for combining and reorganizing documents: join files into one, split a document into several, and extract, remove, move, swap or rotate pages in Word, Excel, PowerPoint, PDF, Visio, OneNote, OpenDocument, eBook, web, image, text and archive formats, with no Microsoft Office or other software installed.

## Features

- **Join**: Combine whole documents or page ranges, stack images or place them side by side, and join documents of different formats into one PDF.
- **Split**: Write one file per page or a new file at each listed page, and split text files by lines.
- **Page Management**: Extract, remove, move, swap, and rotate pages, change page orientation, and pick the odd or even pages of a range.
- **Passwords**: Add, change, or remove a document's password, open protected documents, and set PDF permissions with an owner password.
- **Document Information**: Read the format, page count, size, and the size of each page.
- **Page Previews**: Render pages to PNG, JPEG, or BMP, into files or into memory.
- **Command Line**: The `groupdocs-merger` command merges, splits, extracts, and removes pages without writing code.
- **On-Premise**: No Microsoft Office or other software required.

## Supported File Formats

GroupDocs.Merger for Python via .NET supports a wide range of file formats, including Word, Excel, PowerPoint, PDF, Visio, OneNote, OpenDocument, eBooks, Web, Images, Text, Archives, Audio, and many others. See the [full list of supported formats](https://docs.groupdocs.com/merger/python-net/supported-document-formats/) for details.

## Get Started

1. **Set Up Environment**: Ensure that [Python 3.6+](https://www.python.org/downloads/) is installed on your system. The package itself supports Python 3.5-3.14; the examples use f-strings and need 3.6+.

2. **Get the Code**: Clone or download this repository.

   ```bash
   git clone git@github.com:groupdocs-merger/GroupDocs.Merger-for-Python-via-.NET.git
   ```

3. **Navigate to the `Examples` Folder**

   ```bash
   cd ./GroupDocs.Merger-for-Python-via-.NET/Examples
   ```

4. **Install Package**: install dependencies with pip:

   ```bash
   pip install -r requirements.txt
   ```

   Alternatively, download the platform-specific `.whl` file from the [GroupDocs Releases](https://releases.groupdocs.com/merger/python-net/) website (`win_amd64`, `manylinux*_x86_64`, `macosx_*_arm64`, `macosx_*_x86_64`) and `groupdocs_shared_net-26.11.0-py3-none-any.whl` from PyPI into one folder, for example `wheels`, and install both from there:

   ```bash
   pip install --no-index --find-links ./wheels groupdocs-merger-net
   ```

5. **Configure License (Optional)**: `run_all_examples.py` applies a license automatically when the `GROUPDOCS_LIC_PATH` environment variable holds the absolute path of your `.lic` file.

   With a license applied, examples run with the full feature set; without one, only the first three pages of a document are processed, and every result carries an evaluation notice. Get a free 30-day [temporary license](https://purchase.groupdocs.com/temporary-license) for evaluation.

6. **Run the Examples**: To run all the examples, execute the following command:

   ```bash
   python ./run_all_examples.py
   ```

   You can also run individual examples by navigating to the folder containing the example script and running it. Output files are placed in the same folder as the script file.

## Run with Docker

The repository ships a `Dockerfile` that builds a Linux image with Python 3.13, the system packages the examples need (`libicu-dev`, `libfontconfig1`, `ttf-mscorefonts-installer`), and the `groupdocs-merger-net` package preinstalled.

```bash
# Build the image
docker build -t merger-examples .

# Run unlicensed (evaluation mode)
docker run --rm merger-examples

# Run with a license mounted from the host
docker run --rm \
    -v /path/to/license:/lic:ro \
    -e GROUPDOCS_LIC_PATH=/lic/your-license.lic \
    merger-examples
```

On Windows with Git Bash, set `export MSYS_NO_PATHCONV=1` before `docker run` to prevent MSYS from rewriting the mounted license path.

## AI agents and LLM integration

The `groupdocs-merger-net` wheel ships a bundled `AGENTS.md` reference for AI coding assistants (Claude Code, Cursor, GitHub Copilot in agent mode, and similar). Once the package is installed, the reference is discovered automatically at `groupdocs/merger/AGENTS.md` — it covers canonical imports, quick-start usage, licensing, the API surface table, and troubleshooting.

For on-demand documentation lookups, combine the bundled `AGENTS.md` with the GroupDocs MCP server at `https://docs.groupdocs.com/mcp`. See the [AI agents and LLM integration](https://docs.groupdocs.com/merger/python-net/agents-and-llm-integration/) page for the per-tool setup snippets.

For an agent that works with documents itself, rather than writing code, the [GroupDocs.Merger MCP server](https://docs.groupdocs.com/merger/mcp/) runs locally, with nothing uploaded.

## Continuous integration

The `.github/workflows/` directory contains the CI matrix that runs the full example suite on every push. The matrix is reproducible locally via the `Dockerfile` above.

## More Resources

Find additional details and examples in the [GroupDocs.Merger for Python via .NET documentation](https://docs.groupdocs.com/merger/python-net/).

We also offer **GroupDocs.Merger** packages for other platforms:
* [**GroupDocs.Merger for .NET**](https://products.groupdocs.com/merger/net/)
* [**GroupDocs.Merger for Java**](https://products.groupdocs.com/merger/java/)
* [**GroupDocs.Merger for Node.js via Java**](https://products.groupdocs.com/merger/nodejs-java/)

---

[Product Page](https://products.groupdocs.com/merger/python-net/) | [Docs](https://docs.groupdocs.com/merger/python-net/) | [Demos](https://products.groupdocs.app/merger/family) | [API Reference](https://reference.groupdocs.com/merger/python-net/) | [Blog](https://blog.groupdocs.com/category/merger/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/merger) | [Temporary License](https://purchase.groupdocs.com/temporary-license)
