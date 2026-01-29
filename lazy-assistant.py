import os

path = '/your/path/'
files = os.listdir(path)


def get_clean_extensions(file_list):
    extensions = []
    for file in file_list:
        name, ext = os.path.splitext(file)
        if ext:
            clean_ext = ext.lstrip('.').lower()
            extensions.append(clean_ext)
    return sorted(list(set(extensions)))


extensionFolder = get_clean_extensions(files)

# create folder
for folder in extensionFolder:
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

# 2. move files
for file in files:
    name, ext = os.path.splitext(file)
    ext = ext.lstrip('.').lower()

    if ext:
        old_path = os.path.join(path, file)
        new_path = os.path.join(path, ext, file)

        os.replace(old_path, new_path)
        print(f"Moved: {file} -> {ext}/")
