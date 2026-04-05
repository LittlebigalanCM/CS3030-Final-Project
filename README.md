# Photo Library Automation Tool

A Python and Bash automation tool that organizes, deduplicates, and backs up a photo library in a single command. Built for CS 3030 at Weber State University.

## What It Does

Running `bash setup.sh` kicks off a fully automated workflow:

1. **Backup** — creates a timestamped zip archive of the target folder before touching anything
2. **Deduplicate** — scans all images using MD5 hashing to find exact duplicates and moves them to a `Duplicates` folder
3. **Organize** — reads EXIF metadata from each photo and sorts them into a `Photos/YEAR/YEAR_MM_MONTH` folder structure; photos with no metadata go to `Misc`
4. **Clean up** — removes any empty folders left behind after organizing
5. **Report** — writes a duplicate report and directory summary to the `output/Reports/` folder

## Tech Stack

- **Python** — core automation logic, EXIF parsing, MD5 hashing, zip backup, report generation
- **Bash** — one-step setup script that creates the virtual environment, installs dependencies, and runs the tool
- **Pillow** — image processing and EXIF metadata extraction

## Project Structure

```
.
├── setup.sh               # Entry point — run this to execute the full workflow
├── requirements.txt
├── reflection.md
├── README.md
├── src/
│   ├── automation.py      # Main workflow coordinator
│   └── utils.py           # Helper functions (hashing, file ops, metadata, reports)
├── test_photos/           # Drop photos here to process them
└── output/                # Generated reports (git ignored)
```

## How to Run

```bash
bash setup.sh
```

That's it. The script handles environment setup and launches the automation. Make sure you have Python 3 installed.

## Key Features

- **MD5 hashing** for reliable duplicate detection — compares file content, not just names
- **EXIF metadata parsing** to sort photos by the date they were actually taken
- **Collision handling** when moving files — if a filename already exists in the destination, it appends a counter rather than overwriting
- **Non-destructive** — creates a full backup before making any changes
- **Clean architecture** — logic split across `automation.py` (workflow) and `utils.py` (helpers) for easy extension
