import os
import sys
categories = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv"],
    "videos": [".mp4", ".mov", ".avi", ".mkv"],
    "audio": [".mp3", ".wav", ".flac"],
    "others": []
}


def get_path():
    path = input(
        "Enter the path of the folder with files to rename: ").strip('"')
    if os.path.isfile(path):
        print("File found! Folder needed!!")
        sys.exit()
    if not os.path.exists(path):
        print("The path doesn't exist please enter a valid path!")
        sys.exit()
    return path


def get_files(path):
    file = os.listdir(path)
    files = []
    for item in file:
        full_path = os.path.join(path, item)
        if os.path.isfile(full_path):
            name, extension = os.path.splitext(item)
            files.append({
                "name": name,
                "extension": extension,
                "full path": full_path
            })
    return (files)


def categorize_files(all_files, categories):
    categorized = {}

    for file in all_files:
        extension = file["extension"].lower()
        matched = False

        for category_name, valid_extensions in categories.items():
            if extension in valid_extensions:
                categorized[category_name] = categorized.get(category_name, [])
                categorized[category_name].append(file)
                matched = True
                break

        if not matched:
            categorized["others"] = categorized.get("others", [])
            categorized["others"].append(file)

    print("\n--- Sorting Results ---")
    for category_name, file_list in categorized.items():
        print(f"\n{category_name}:")
        for f in file_list:
            print(f"  {f['name']}{f['extension']}")

    return categorized


def renaming(path, categorized):
    name = input(
        "Enter the naming scheme of the files(if left empty file is the default): ")
    if name == "":
        name = "file"
    while True:
        print(
            f" Available categories in your folder: {list(categorized.keys())}")
        file_type = input(
            "Enter the type of file you want to rename: ").lower()
        if file_type in categorized:
            print(f"\nRenaming {file_type} files!")
            chosen_list = categorized[file_type]
            for index, f in enumerate(chosen_list, start=1):
                old_path = f["full path"]
                extension = f["extension"]
                original_name = f["name"]
                if os.path.isfile(old_path):
                    new_name = f"{name}_{index}{extension}"
                    new_path = os.path.join(path, new_name)
                    collision_index = index
                    while os.path.exists(new_path):
                        collision_index += 1
                        new_name = f"{name}_{collision_index}{extension}"
                        new_path = os.path.join(path, new_name)
                    try:
                        os.rename(old_path, new_path)
                        print(
                            f"Success: {original_name}{extension} into {new_name}")

                    except PermissionError:
                        print(
                            f"SKIPPED: {original_name}{extension} - Permission denied. Is the file open?")

                    except Exception as e:
                        print(
                            f"ERROR: Could not rename {original_name}{extension}. Reason: {e}")
            break
        else:
            print(
                f"'{file_type}' not found in your folder. Available categories: {list(categorized.keys())}")


if __name__ == "__main__":
    path = get_path()
    files = get_files(path)
    categorized = categorize_files(files, categories)
    renaming(path, categorized)
    input("Press enter to exit")
