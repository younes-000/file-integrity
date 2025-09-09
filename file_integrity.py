import hashlib
import os 

def calcul_256(file_path):
   sha256_hash = hashlib.sha256()
   with open(file_path,"rb") as f:
       while True:
           data = f.read(65536)
           if not data:
                break
           sha256_hash.update(data)
   return sha256_hash.hexdigest()
           

def check_integrity(directory_path):
    if not os.path.exists(directory_path) or not os.path.isdir(directory_path):
        print(f"Directory {directory_path} does not exist or is not a directory.")
        return
    
    for root, _, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root,file)
            calcul_hash = calcul_256(file_path)
            print(f"File: {file_path}, SHA-256: {calcul_hash}")

if __name__ == "__main__":
    directory_path = '.'  # repertoire actuel
    check_integrity(directory_path)


