# File Sorter

Recursively reads files from a source folder and copies them into subfolders of an output folder, organised by file extension.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py <source_folder> <output_folder>
```

**Example:**

```bash
python main.py ~/Downloads ~/sorted
```

Files are copied into `<output_folder>/<extension>/`. Files without an extension go into `no_extension/`.

## Testing

A sample source folder is included for quick testing:

```bash
python main.py test_env/source test_env/output
```

`test_env/source` contains files of various extensions across nested subfolders (`docs/`, `images/`) and a file with no extension.
