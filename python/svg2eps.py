#!/usr/local/bin/python3
import subprocess
import pathlib

def main():
    file_path = pathlib.Path.cwd()

    # rglob for including subdirectories
    for file in file_path.glob('*.svg'):
        filename = pathlib.Path(file).stem
        subprocess.run(['inkscape', '--export-filename=' + f'{filename}.eps', f'{filename}.svg'])
    
if __name__ == '__main__':
    main()