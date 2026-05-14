import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Missing input file!", file=sys.stderr)
        sys.exit()
    infilename = sys.argv[1]

    search_hurray = "HUR"
    search_final_single_point_energy = "INGL"
    search_vibrational_frequency = "L FR"
    search_final_gibbs_free_energy = "l Gi"
    found_hurray = False
    output = ""

    with open(infilename, "r") as file:
        lines = file.readlines()

    for line_number in range(len(lines)):
        if search_hurray in lines[line_number]:
            found_hurray = True
            print(f"{line_number}: {lines[line_number]}")
            # print(lines[line_number])
            line_number_old = line_number
            break

    if not found_hurray:
        print(f"Error: The optimization has not converged!")
        sys.exit(1)


    for line_number in range(line_number_old, len(lines)):
        if search_final_single_point_energy in lines[line_number]:
            print(f"{line_number}: {lines[line_number]}")
            output += lines[line_number]
            line_number_old = line_number
            break

    
    for line_number in range(line_number_old, len(lines)):
        if search_vibrational_frequency in lines[line_number]:
            for i in range(line_number, line_number + 16):
                print(f"{i}: {lines[i]}", end="")
            for _ in range(2):
                print("...")
            line_number_old = i
    

    for line_number in range(line_number_old, len(lines)):
        if search_final_gibbs_free_energy in lines[line_number]:
            print(f"{line_number}: {lines[line_number]}")
            output += lines[line_number]
            break
    
    with open("short.out", "w") as outfile:
        outfile.write(output)
    