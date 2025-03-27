import sys
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <filename>")
        return

    filename = sys.argv[1]
    try:
        with open(filename, 'r') as file:
            buffer = file.read(25)

        buffer = buffer[:25] + '\0'
        modified_buffer = ''.join([chr(ord(buffer[i]) - i) for i in range(len(buffer) - 1)])
        print(modified_buffer)
    except Exception as e:
        print("An error occurred: {}".format(e))

if __name__ == "__main__":
    main()
