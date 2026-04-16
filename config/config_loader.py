import os
from .encryption import encryt_data, decrytp_data, generate_key


KEY_FILE = "config/api_keys.enc"
SECRETE_FILE ="config/secrete.key"

def setup_key():
    print("\n--- First time setup---")

    keys = {
        "virustotal": input("Enter VirusTotal API Key: "),
        "abuseipdb": input("Enter AbuseIPDB API Key: "),
        "otx": input("Enter AlienVault OTX API Key: "),
        "spyse": input("Enter Spyse API Key: "),
        "urlscan": input("Enter URLScan API Key: "),
        "emailrep": input("Enter EmailRep API Key: ")
    }

    key = generate_key()

    #save encryption key
    with open(SECRETE_FILE, "wb") as f:
        f.write(key)

        encrypted = encryt_data(str(keys), key)

        #save encrypted API keys 
        with open(KEY_FILE, "wb") as f:
            f.write(encrypted)

            print("\n API keys saved secuirity!")


def load_keys():
    if not os.path.exists(KEY_FILE):
        setup_key()

    # 🔁 Always load AFTER setup
    with open(SECRETE_FILE, "rb") as f:
        key = f.read()

    with open(KEY_FILE, "rb") as f:
        encrypted = f.read()

    decrypted = decrytp_data(encrypted, key)

    return eval(decrypted)

