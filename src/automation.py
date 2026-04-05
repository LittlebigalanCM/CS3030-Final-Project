"""automation.py coordinates the primary systems automation workflow executed by setup.sh."""
import os
from utils import find_all_images, hash_file, move_file, create_backup, get_photo_metadata, get_destination_folder, write_duplicate_report, write_directory_summary, remove_empty_folders

script_dir = os.path.dirname(os.path.abspath(__file__))
TARGET_FOLDER = os.path.join(script_dir, "..", "test_photos")
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp', '.heic', '.heif'}
EXCLUDE_FOLDERS = {'Backups', 'Photos', 'Duplicates'}

def find_duplicates(images):
    hash_map = {}
    duplicates = []

    for filepath in images:
        file_hash = hash_file(filepath)

        if file_hash in hash_map:
            duplicates.append((filepath, hash_map[file_hash]))
        else:
            hash_map[file_hash] = filepath

    return duplicates

def main():
    print("Starting automation...")
    print(f"Target folder: {TARGET_FOLDER}")

    duplicates_folder = os.path.join(TARGET_FOLDER, "Duplicates")
    photos_folder = os.path.join(TARGET_FOLDER, "Photos")
    backups_folder = os.path.join(TARGET_FOLDER, "Backups")

    print("Creating Backup...")
    create_backup(TARGET_FOLDER, backups_folder)

    print("Finding Duplicates...")
    images = find_all_images(TARGET_FOLDER, IMAGE_EXTENSIONS, EXCLUDE_FOLDERS)
    duplicates = find_duplicates(images)
    
    print(f"Found {len(duplicates)} duplicates.")

    for duplicate, original in duplicates:
        move_file(duplicate, duplicates_folder)
        print(f"Moved {duplicate} to {duplicates_folder}")

    print(f"Moved {len(duplicates)} duplicates to {duplicates_folder}")
    
    print("Organizing Photos...")
    remaining_images = find_all_images(TARGET_FOLDER, IMAGE_EXTENSIONS, EXCLUDE_FOLDERS)
    
    organized_count = 0
    misc_count = 0

    for filepath in remaining_images:
        photo_date = get_photo_metadata(filepath)
        destination = get_destination_folder(photos_folder, photo_date)
        move_file(filepath, destination)

        if photo_date is None:
            misc_count += 1
        else:
            organized_count += 1

    print(f"Organized {organized_count} photos.")
    print(f"Moved {misc_count} photos to Misc folder.")

    remove_empty_folders(TARGET_FOLDER, EXCLUDE_FOLDERS)

    print("Writing Reports...")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_folder = os.path.join(script_dir, "..", "output")
    write_duplicate_report(duplicates, output_folder)
    write_directory_summary(TARGET_FOLDER, output_folder)

    print("Automation complete.")

if __name__ == "__main__":
    main()
