"""utils.py stores helper functions shared by automation modules when the project is expanded."""
import os
import hashlib
import shutil
import zipfile
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS

def create_backup(source_folder, backup_folder):
    os.makedirs(backup_folder, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
    zip_filename = f"backup_{timestamp}.zip"
    zip_path = os.path.join(backup_folder, zip_filename)

    print(f"Creating backup at {zip_path}")

    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_folder):
            dirs[:] = [d for d in dirs if d not in ('Backups', 'Photos', 'Duplicates')]
            
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, source_folder)
                zipf.write(file_path, arcname)

    print(f"Backup created at {zip_path}")
    return zip_path

def find_all_images(folder, extensions, exclude_folders=None):
    if exclude_folders is None:
        exclude_folders = set()

    images = []

    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in exclude_folders]
        
        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            if ext in extensions:
                full_path = os.path.join(root, filename)
                images.append(full_path)
    
    return images

def hash_file(filepath):
    hasher = hashlib.md5()

    with open(filepath, 'rb') as file:
        while chunk := file.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def move_file(source, destination_folder):
    os.makedirs(destination_folder, exist_ok=True)

    filename = os.path.basename(source)
    destination = os.path.join(destination_folder, filename)

    if os.path.exists(destination):
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(destination):
            destination = os.path.join(destination_folder, f"{base}_({counter}){ext}")
            counter += 1
    
    shutil.move(source, destination)
    return destination

def get_photo_metadata(filepath):
    try:
        image = Image.open(filepath)
        exif_data = image._getexif()

        if exif_data:
            for tag_id, value in exif_data.items():
                tag_name = TAGS.get(tag_id, tag_id)
                if tag_name == 'DateTimeOriginal':
                    return datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
    except Exception as e:
        print(f"Error reading metadata from {filepath}: {e}")
    return None

def get_destination_folder(photos_folder, photo_metadata):
    if photo_metadata is None:
        return os.path.join(photos_folder, "Misc")
    
    year = str(photo_metadata.year)
    month_num = f"{photo_metadata.month:02d}"
    month_name = photo_metadata.strftime("%B")
    
    month_folder = f"{year}_{month_num}_{month_name}"
    return os.path.join(photos_folder, year, month_folder)

def remove_empty_folders(folder, exclude_folders=None):
    if exclude_folders is None:
        exclude_folders = set()
    
    for root, dirs, files in os.walk(folder, topdown=False):
        folder_name = os.path.basename(root)
        if folder_name in exclude_folders:
            continue
        
        if not files and not os.listdir(root):
            try:
                os.rmdir(root)
                print(f"Removed empty folder: {root}")
            except Exception as e:
                print(f"Error removing folder {root}: {e}")
                
def write_duplicate_report(duplicates, output_folder):
    os.makedirs(os.path.join(output_folder, "Reports"), exist_ok=True)
    report_path = os.path.join(output_folder, "Reports", "duplicates_report.txt")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(report_path, 'w') as file:
        file.write(f"Duplicate Report - {timestamp}\n")
        file.write("=" * 50 + "\n\n")
        file.write(f"Found {len(duplicates)} duplicate files.\n\n")

        if duplicates:
            file.write(f"{'DUPLICATE':<60} ORIGINAL\n")
            file.write(f"{'-'*60} {'-'*40}\n")
            for duplicate, original in duplicates:
                file.write(f"{duplicate:<60} {original}\n")
    
    print(f"Duplicate report written to {report_path}")
    return report_path


def write_directory_summary(target_folder, output_folder):
    os.makedirs(os.path.join(output_folder, "Reports"), exist_ok=True)
    summary_path = os.path.join(output_folder, "Reports", "directory_summary.txt")
    photos_folder = os.path.join(target_folder, "Photos")
    duplicates_folder = os.path.join(target_folder, "Duplicates")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(summary_path, 'w') as file:
        file.write(f"Directory Summary - {timestamp}\n")
        file.write("=" * 50 + "\n\n")
        
        file.write("PHOTOS FOLDER:\n")
        file.write("-" * 30 + "\n")
        photos_total = 0
        if os.path.exists(photos_folder):
            for root, dirs, files in os.walk(photos_folder):
                if files:
                    relative_path = os.path.relpath(root, target_folder)
                    file.write(f"  {relative_path}: {len(files)} files\n")
                    photos_total += len(files)
        file.write(f"\n  Total photos: {photos_total}\n\n")
        
        file.write("DUPLICATES FOLDER:\n")
        file.write("-" * 30 + "\n")
        dup_count = 0
        if os.path.exists(duplicates_folder):
            dup_count = len([f for f in os.listdir(duplicates_folder) if os.path.isfile(os.path.join(duplicates_folder, f))])
        file.write(f"  Duplicates: {dup_count} files\n")
    
    print(f"Directory summary written to {summary_path}")
    return summary_path