from config.config_loader import load_keys
from modules import virustotal, abuseipdb

def main():
    keys = load_keys()

    ip = input("\nEnter IP address to analyze: ")

    print("\nChecking threat intelligence...\n")

    vt_result = virustotal.check_ip(ip, keys["virustotal"])
    abuse_result = abuseipdb.check_ip(ip, keys["abuseipdb"])

    print("---- VirusTotal ----")
    print(vt_result)

    print("\n---- AbuseIPDB ----")
    print(abuse_result)

if __name__ == "__main__":
    main()