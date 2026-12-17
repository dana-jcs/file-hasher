import hashlib


def hash_file(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                h.update(chunk)
    except FileNotFoundError:
        print("File not found:", path)
        return None
    except PermissionError:
        print("No permission to read:", path)
        return None
    return h.hexdigest()


import os

folder = "test_folder"

for name in sorted(os.listdir(folder)):
    path = os.path.join(folder, name)
    print(hash_file(path), name)
