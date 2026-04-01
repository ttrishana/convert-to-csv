import csv

def parse_file_to_csv(input_file, output_file):
    """
    Reads a text file, extracts substrings from lines starting with '***' as keys,
    and substrings from the subsequent lines as values, then writes to a CSV file.

    Args:
        input_file (str): Path to the input text file.
        output_file (str): Path to the output CSV file.
    """
    data = {}

    with open(input_file, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    i = 0
    file_num = ""
    age = ""
    while i < len(lines):
        line = lines[i].rstrip("\n")

        if line.startswith("From"):
            start = line.find("<") + 1
            end = line.find(".", start)
            file_num = line[start:end].strip()
            age = file_num[1] + ";" + file_num[3]

        if line.startswith("***"):
            start = line.find("line") + len("line")
            end = line.find(".", start)
            line_number = line[start:end].strip()

            # Check if there is a subsequent line
            if i + 1 < len(lines):
                next_line = lines[i + 1].rstrip("\n")
                sentence = next_line.split(")", 1)[1].strip()
                i += 2  # Skip the next line since it's already consumed
            else:
                sentence = ""  # No subsequent line, set value to empty
                i += 1
            data[line_number] = [file_num, age, sentence]
        else:
            i += 1

    # Write dictionary to CSV
    with open(output_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Line Number", "File Number", "Age", "Sentence"])  # Header row
        for key, values in data.items():
            writer.writerow([key] + values)

    print(f"CSV written to '{output_file}' with {len(data)} entries.")

if __name__ == "__main__":
    input_file = " Wh-Word Output_Adam_BrownCorpus.txt"  # Replace with your input file path
    output_file = "output.csv"  # Replace with your desired output file path
    parse_file_to_csv(input_file, output_file)