import zipfile
import pathlib

def make_archive(filepaths, destination):
    destination_path = pathlib.Path(destination, "archive.zip")
    with zipfile.ZipFile(destination_path, 'w')  as archive:
        for filepath in filepaths:
            filepath_obj = pathlib.Path(filepath)
            archive.write(filepath, arcname=filepath_obj.name)



if __name__ == '__main__':
    make_archive(['sample1.txt', 'sample2.js', 'sample3.ts'], 'zips')