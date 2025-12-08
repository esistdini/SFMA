#!/usr/bin/python3
#sfma.py 
#SFMA - Static File Malware Analysis is a automated helper tool to analyse a file
#Developer by Dinesh Aswin S (esistdini)

from pathlib import Path
from datetime import datetime

from modules import file_identification
from modules import hash_detector
from modules import metadata
from modules import die_module
from modules import string_analysis

def main():

    file_name = input("Enter the file name with full path >>> ")
    current_time = datetime.now().strftime("%d%m%Y_%H%M%S")
    file_path = Path(file_name)
    if file_path.exists():
        file_size_bytes = Path(file_name).stat().st_size
        print("File Bytes : " + str(file_size_bytes))
        print("File in MB : " + str(file_size_bytes/(1024*1024)))
        print("File in GB : " + str(file_size_bytes/(1024 * 1024 * 1024)))
        file_identification.file_type(file_name)
        hash_detector.compute_hash(file_name,"md5")
        hash_detector.compute_hash(file_name,"sha1")
        hash_detector.compute_hash(file_name,"sha256")
        metadata.pe_header_info(file_name)
        die_module.die_module(file_name)
        string_analysis.string_analysis(file_name)
        
    else:
        print("File does not exist in the given path\nExiting...")
        exit(0)

def generate_report():
    pass

main()