import os


def crearFolder(destiny_path, filenamex, month):
    full_path = os.path.join(destiny_path, filenamex[0], month)
    os.makedirs(full_path, exist_ok=True)
    return full_path