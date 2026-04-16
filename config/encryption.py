from cryptography.fernet import Fernet


# Generate a new encryption key 

def generate_key():
    return Fernet.generate_key()

# Encrypt data 
def encryt_data(data, key):
    f = Fernet(key)
    return f.encrypt(data.encode())


#decryt data 
def decrytp_data(data, key):
    f = Fernet(key)
    return f.decrypt(data).decode()



