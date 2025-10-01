import sys
from collections import Counter

# Base class to hold and process input data
class DataProcessor:
    def __init__(self, data):
        self.data = data
        self.total = len(self.data)  # Total count of elements in data

# Processes numeric data: parses integers from input lines, skipping invalid tokens
class NumberSorter(DataProcessor):
    def __init__(self, data):
        self.flat = []
        for line in data:
            for token in line.split():
                try:
                    self.flat.append(int(token))
                except ValueError:
                    # Notify about invalid tokens that are not convertible to integers
                    output_display(f'"{token}" is not a long. It will be skipped.')
                    continue
        super().__init__(self.flat)

    # Prints summary based on sorting type ('natural' or 'byCount')
    def print_summary(self, sorting_type):
        if sorting_type == 'natural':
            output_display(f'Total numbers: {self.total}.')
            sorted_data = sorted(self.data)
            output_display(f'Sorted data: {" ".join(map(str, sorted_data))}')
        elif sorting_type == 'byCount':
            output_display(f'Total numbers: {self.total}.')
            counter = Counter(self.data)
            # Sort by frequency ascending, then by value ascending
            sorted_by_count = sorted(counter.items(), key=lambda x: (x[1], x[0]))
            for val, count in sorted_by_count:
                percentage = count * 100 / self.total
                output_display(f'{val}: {count} time(s), {int(percentage)}%')

# Processes word data: extracts words from input lines
class WordSorter(DataProcessor):
    def __init__(self, data):
        self.flat = [word for line in data for word in line.split()]
        super().__init__(self.flat)

    # Prints summary based on sorting type ('natural' or 'byCount')
    def print_summary(self, sorting_type):
        output_display(f'Total words: {self.total}.')
        if sorting_type == 'natural':
            sorted_data = sorted(self.data)
            output_display(f'Sorted data: {" ".join(map(str, sorted_data))}')
        elif sorting_type == 'byCount':
            counter = Counter(self.data)
            sorted_by_count = sorted(counter.items(), key=lambda x: (x[1], x[0]))
            for val, count in sorted_by_count:
                percentage = count * 100 / self.total
                output_display(f'{val}: {count} time(s), {int(percentage)}%')

# Processes line data: uses each line as a data element
class LineSorter(DataProcessor):
    def __init__(self, data):
        super().__init__(data)

    # Prints summary based on sorting type ('natural' or 'byCount')
    def print_summary(self, sorting_type):
        output_display(f'Total lines: {self.total}.')
        if sorting_type == 'natural':
            sorted_data = sorted(self.data)
            output_display('Sorted data:')
            output_display('\n'.join(sorted_data))
        elif sorting_type == 'byCount':
            counter = Counter(self.data)
            sorted_by_count = sorted(counter.items(), key=lambda x: (x[1], x[0]))
            for val, count in sorted_by_count:
                percentage = count * 100 / self.total
                output_display(f'{val}: {count} time(s), {int(percentage)}%')

# --- Main Program Logic ---

lines = []  # List to store input data lines
input_file = ''  # Path to input file, if any
output_file = ''  # Path to output file, if any

def output_display(msg):
    """
    Handles output by writing to the output file if specified,
    otherwise prints to the console.
    Appends a newline for readability.
    """
    if output_file and sorting_type:
        with open(output_file, 'a', encoding='utf-8') as f:
            f.write(msg + '\n')
    else:
        print(msg)

# Validate and warn about unrecognized command-line arguments
for arg in sys.argv:
    if arg not in ['-dataType', '-sortingType', 'long', 'word', 'line', 'natural', 'data.dat',
                   '-outputFile', '-inputFile', 'out.txt', 'input.txt', 'byCount', 'main.py']:
        print(f'"{arg}" is not a valid parameter. It will be skipped.')

# Parse output file argument
if '-outputFile' in sys.argv:
    if sys.argv[1]:
        output_file = sys.argv[sys.argv.index('-outputFile') + 1]

# Parse input file argument, exit if not defined properly
if '-inputFile' in sys.argv:
    try:
        input_file = sys.argv[sys.argv.index('-inputFile') + 1]
    except IndexError:
        print("No file defined!")
        exit()

# Clear output file if it exists, to avoid appending to old content
if output_file:
    with open(output_file, 'w', encoding='utf-8') as f:
        pass

# Read input data either from file or stdin
if input_file:
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f'File "{input_file}" not found.')
else:
    try:
        while True:
            lines.append(input())
    except EOFError:
        pass

# Set default data and sorting types
data_type = 'word'
sorting_type = 'natural'

# Parse and validate dataType argument
if '-dataType' in sys.argv:
    try:
        value = sys.argv[sys.argv.index('-dataType') + 1]
        if value in ['long', 'word', 'line']:
            data_type = value
        else:
            print("Invalid data type. Using default: word.")
    except IndexError:
        print("No data type defined!")
        exit()

# Parse and validate sortingType argument
if '-sortingType' in sys.argv:
    try:
        value = sys.argv[sys.argv.index('-sortingType') + 1]
        if value in ['natural', 'byCount']:
            sorting_type = value
        else:
            print("Invalid sorting type. Using default: natural.")
            raise IndexError
    except IndexError:
        print("No sorting type defined!")
        exit()

# Instantiate appropriate processor based on data type
if data_type == 'long':
    processor = NumberSorter(lines)
elif data_type == 'word':
    processor = WordSorter(lines)
elif data_type == 'line':
    processor = LineSorter(lines)

# Execute the sorting and display results
processor.print_summary(sorting_type)