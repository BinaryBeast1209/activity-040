def copy_odd_lines(input_file, output_file):
    with open(input_file, 'r') as file:
        lines = file.readlines()
    with open(output_file, 'w') as file:
        for i in range(len(lines)):
            if (i + 1) % 2 != 0:
                file.write(lines[i])

# Example usage
input_file = 'input.txt'
output_file = 'output.txt'
copy_odd_lines(input_file, output_file)