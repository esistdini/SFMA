# SFMA - Static File Malware Analysis 

SFMA is a beginner friendly program that performs various Static file analysis on a file and generate a report.

## 1 - File Identification 

1. Determine the file type using magic byte of the file.
2. Find file size 

## 2 - Hashing file

1. Computer file hash in MD5, SHA-1 and SHA-256

## 3 - Metadata Analysis 

1. Search for Compiler information, Timestamps, Section names and sizes

## 4 - Detects Packers or Obfuscation 

1. Identify packers, compressors or protectors using `DIE (Detect it easy)` python library

## 5 - String analysis 

1. Search for strings with API names, URLs, IP Address or domain names.
2. Finds potential registry path usage, file path usage 

## 6 - Report Generation

1. After performing the scan, report will be generated from the data collected and saved in a clean HTML output 
2. Output file name format will be `filename_DDMMYYYY_HHmmSS.html`