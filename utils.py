import os


def crearFolder(destiny_path, fileNamex, month):
    os.makedirs(destiny_path + fileNamex[0] + "_" + month)
    endDir = destiny_path + fileNamex[0] + "_" + month
    return endDir

