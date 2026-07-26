import sys
from os import listdir
# from os.path import splitext
from pathlib import Path
import math

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Missing folder!", file=sys.stderr)
        sys.exit()
    foldername = sys.argv[1]

    allfiles = sorted([f for f in listdir(foldername) if Path(f).suffix == ".xyz"])

    highest_number = -float("inf")
    file_with_highest = ""
    
    for filename in allfiles:
        filepath = foldername + "/" + filename

        with open(filepath, "r") as file:
            next(file)
            the_line = next(file)
            single_point_energy = float(the_line.rsplit(" ", 1)[1])

            if single_point_energy > highest_number:
                highest_number = single_point_energy
                file_with_highest = filename

            print(filename, single_point_energy)

    print(f"\nThe highest SPE of {highest_number} is in {file_with_highest}")