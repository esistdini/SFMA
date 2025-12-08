#String analysis module
#Utilizes iocextract, re and pefile library

import iocextract
import re
import pefile

REG_PATH = re.compile(
    r"(HKEY_LOCAL_MACHINE|HKEY_CURRENT_USER|HKLM|HKCU|Software\\[^\\]+(?:\\[^\\]+)*)",
    re.IGNORECASE,
)

FILE_PATH = re.compile(
    r"[A-Za-z]:\\(?:[^\\/:*?\"<>|\r\n]+\\)*[^\\/:*?\"<>|\r\n]*",
    re.IGNORECASE,
)

def extract_strings(data):
    """Extract printable ASCII strings from bytes."""
    return re.findall(rb"[ -~]{4,}", data)


def string_analysis(filepath):
    raw = open(filepath, "rb").read()
    strings = b"\n".join(extract_strings(raw)).decode("latin-1", errors="ignore")
    urls = list(iocextract.extract_urls(strings))
    ips = list(iocextract.extract_ips(strings))
    emails = list(iocextract.extract_emails(strings))
    reg_paths  = sorted(set(REG_PATH.findall(strings)))
    file_paths = sorted(set(FILE_PATH.findall(strings)))
    try:
        pe = pefile.PE(filepath)
        apis = []
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            for imp in entry.imports:
                if imp.name:
                    apis.append(imp.name.decode())
    except Exception:
        apis = [] 

    print("URLs : ",  urls)
    print("\nIPs : ", ips )
    print("\nEmails : ",  emails)
    print("\nRegistry Paths : ", reg_paths)
    print("\nFile Paths : ", file_paths)
    print("\nAPIs : ", apis)

