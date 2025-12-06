#!/usr/bin/python3
#sfma.py 
#SFMA - Static File Malware Analysis is a automated helper tool to analyse a file
#Developer by Dinesh Aswin S (esistdini)

from pathlib import Path

from modules import file_identification

def main():

    file_name = input("Enter the file name with full path >>> ")
    file_path = Path(file_name)
    if file_path.exists():
        file_size_bytes = Path(file_name).stat().st_size
        file_type = file_identification.file_type(file_name)
        print(file_type)
    else:
        print("File does not exist in the given path\nExiting...")
        exit(0)

main()