import sys
import os


def main():
    if len(sys.argv) < 2:
        print("Missing input file!", file=sys.stderr)
        sys.exit()
    infilename: str = sys.argv[1]

    # Enter path of original input file here:
    original_inp_file: str = ""
    current_working_directory: str = os.getcwd()
    foldername: str = os.path.basename(os.path.normpath(current_working_directory))
    print(foldername)


    xyz_files: list[str] = []
    for file in os.listdir(current_working_directory):
        if file.endswith(".xyz"):
            xyz_files.append(file)
            print(f"{os.path.splitext(file)[0]}")


    if (len(xyz_files)) < 1:
        print("No files were found:")
        return


    print("The following .xyz files were found:")
    for xyz_file in xyz_files:
        print(f"\t{xyz_file}")
    print()
    
    if (len(xyz_files)) > 1:
        print("Nothing has been written for this use case yet.")
        return


    if (len(xyz_files)) == 1:
        print(f"The file that will be used is \"{xyz_files[0]}\"")
    #     print(f"Do you want to use \"{xyz_files[0]}\" as the name for the input file?")
    #     answer: str = input("Enter yes or no [y/n]: ")
    #     if answer == "n":
    #         return
    #     elif answer != "y":
    #         print("Wrong key, but oh well. You pressed n.")
    #         return
        
    #     print("You proceed.")

    optTarget: str = "GS"
    print(f"The optTarget is currently set to {optTarget}.")
    new_optTarget: str = input(f"Enter yes [y] if you want to change to \"TS\", otherwise enter any other key: ")
    if new_optTarget == "y":
        optTarget = "TS"


    with open(original_inp_file, "r") as infile:
        lines = infile.read() 

    old_inputfile: str = "InputXYZ.xyz"
    new_inputfile: str = xyz_files[0]


    lines = lines.replace(old_inputfile, new_inputfile) 
    lines = lines.replace("\"GS\"", "\"" + optTarget + "\"")

    for line_number in range(5):
        print(f"{line_number}: {lines[line_number]}", end='')


    with open(f"{foldername}_16_CmpOFSP.inp", "w") as outfile:
        outfile.writelines(lines)



if __name__ == "__main__":
    main()