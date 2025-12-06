#File Type Identification Module
#Utilizes magic library from python to determine the file type through magic bytes

from magic import magic

def file_type(filename):
    
    file_mime = magic.from_file(filename,mime=True)
    return file_mime
