#Detect it easy module
#Utilizes die-python to perform tasks associated with die

import die 

def die_module(filename):
    print(die.scan_file(filename, die.ScanFlags.RESULT_AS_JSON, str(die.database_path/'db') ))

