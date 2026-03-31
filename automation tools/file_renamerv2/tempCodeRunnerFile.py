def renaming(path, files, categorized):
#     name = input(
#         "Enter the naming scheme of the files(if left empty file is the default): ")
#     print("Pool of type of data images,documents,videos,audio,others")
#     type = input("Enter the type of file you want to rename: ").lower()
#     if type in categorized:
#         print(f"Renaming {type} files!")
#         for category, extensions in enumerate(categorized,start=1):
#             old_path = os.path.join(path, file_name)
#             if os.path.isfile(old_path):
#     for index, file_name in enumerate(files, start=1):
#         old_path = os.path.join(path, file_name)
#         if os.path.isfile(old_path):
#             extension = os.path.splitext(file_name)[1]
#             if name == "":
#                 new_name = f"file_{index}{extension}"
#                 new_path = os.path.join(path, new_name)
#             else:
#                 new_name = f"{name}_{index}{extension}"
#                 new_path = os.path.join(path, new_name)
#             while os.path.exists(new_path):
#                 if name == "":
#                     new_name = f"file_{index}{extension}"
#                     new_path = os.path.join(path, new_name)
#                 else:
#                     new_name = f"{name}_{index}{extension}"
#                     new_path = os.path.join(path, new_name)
#             try:
#                 os.rename(old_path, new_path)
#                 print(f"Success: {file_name} into {new_name}")

#             except PermissionError:
#                 print(
#                     f"SKIPPED: {file_name} - Permission denied. Is the file open?")

#             except Exception as e:
#                 print(f"ERROR: Could not rename {file_name}. Reason: {e}")
