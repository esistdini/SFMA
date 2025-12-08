#Computes hash for the given file
#Utilizes hashlib library to compute hash 

import hashlib

def compute_hash(filename,hash_type):

    try:
        hash_func = hashlib.new(hash_type)
        with open(filename,'rb') as file:
            chunk_size = 8192
            while chunk := file.read(chunk_size):
                hash_func.update(chunk)
        print(hash_type + " : " + hash_func.hexdigest())
    except Exception as e:
        print("Error occured while computing hash : {e}")

        
