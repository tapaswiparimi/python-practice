'''
import sys
def count_lines(filename):
    with open(filename, "r") as f:
        return len(f.readlines())
    
if __name__ == "__main__":
    filename = sys.argv[1]
    num_lines = count_lines(filename)
    print(f"There are {num_lines} lines in {filename} file")'''

import sys
def search_word(word, string):
    return string.count(word)
if __name__ == "__main__":
    filename = sys.argv[1]
    word = sys.argv[2]
    with open(filename) as f:
        string = f.read()
        n = search_word(word, string)
        print(f"There are {n} occurences of '{word}' in the file {filename}")
