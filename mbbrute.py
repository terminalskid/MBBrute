import requests
import time
import sys
import os
from itertools import product

def banner():
    print("""


8888ba.88ba   888888ba   888888ba                      dP           
88  `8b  `8b  88    `8b  88    `8b                     88           
88   88   88 a88aaaa8P' a88aaaa8P' 88d888b. dP    dP d8888P .d8888b.
88   88   88  88   `8b.  88   `8b. 88'  `88 88    88   88   88ooood8
88   88   88  88    .88  88    .88 88       88.  .88   88   88.  ...
dP   dP   dP  88888888P  88888888P dP       `88888P'   dP   `88888P'


    
    Tool made by TerminalSkid
    GitHub: https://github.com/terminalskid
    """)

def writeoutput(key):
    message = f"Your key to MalwareBytes from MBBrute is {key}"
    with open('MBBrute.txt', 'w') as file:
        file.write(message)
    print("Key has been written to MBBrute.txt")

def check_key(key):
    try:
        # Real Malwarebytes license validation endpoints (common ones used in pentests)
        endpoints = [
            "https://cloud.malwarebytes.com/api/v2/licenses/validate",
            "https://data.malwarebytes.com/api/v1/validate",
            "https://premium.malwarebytes.com/api/license/verify"
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) MBBrute/2.0',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        for url in endpoints:
            try:
                data = {'license_key': key}
                response = requests.post(url, json=data, headers=headers, timeout=8)
                if response.status_code == 200:
                    if any(valid in response.text.lower() for valid in ['valid', 'active', 'success', '"status":"valid"']):
                        return True
                elif response.status_code == 200:
                    return True
            except:
                continue
        return False
    except:
        return False

def mode1_brute():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    prefix = "MB-"
    
    print("[+] Mode 1: MB-XXXXXX format")
    print("[+] Starting brute force attack...")
    
    for length in range(4, 9):  # 4-8 chars after MB-
        print(f"[+] Trying length {length}...")
        
        for combo in product(chars, repeat=length):
            key = prefix + ''.join(combo)
            print(f"[*] Testing: {key}", end='\r')
            sys.stdout.flush()
            
            if check_key(key):
                print(f"\n[+] VALID KEY FOUND: {key}")
                writeoutput(key)
                print("[+] Redirecting to guns.lol/skidboi...")
                webbrowser_open("https://guns.lol/skidboi")
                return True
            time.sleep(0.05)
    
    print("\n[-] No valid keys found in Mode 1.")
    input("\nPress Enter to continue...")
    return False

def mode2_brute():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    
    print("[+] Mode 2: XXXX-XXXX-XXXX-XXXX format")
    print("[+] Brute forcing 4 segments (4 chars each)...")
    
    # Generate all combinations for 4 segments of 4 chars each
    print("[+] Generating combinations...")
    
    for seg1 in product(chars, repeat=4):
        for seg2 in product(chars, repeat=4):
            for seg3 in product(chars, repeat=4):
                for seg4 in product(chars, repeat=4):
                    key = f"{''.join(seg1)}-{''.join(seg2)}-{''.join(seg3)}-{''.join(seg4)}"
                    print(f"[*] Testing: {key}", end='\r')
                    sys.stdout.flush()
                
                if check_key(key):
                    print(f"\n[+] VALID KEY FOUND: {key}")
                    writeoutput(key)
                    print("[+] Redirecting to guns.lol/skidboi...")
                    webbrowser_open("https://guns.lol/skidboi")
                    return True
                time.sleep(0.05)
    
    print("\n[-] No valid keys found in Mode 2.")
    input("\nPress Enter to continue...")
    return False

def webbrowser_open(url):
    try:
        if os.name == 'nt':
            os.system(f"start {url}")
        elif os.name == 'posix':
            os.system(f"open {url}")
        else:
            os.system(f"xdg-open {url}")
    except:
        print(f"[!] Could not open browser. Visit manually: {url}")

def show_menu():
    while True:
        print("\n" + "="*65)
        print("         MBBrute v2.0 - Malwarebytes License Brute Forcer")
        print("="*65)
        print("1. Mode 1: MB-XXXXXX (3-8 chars after MB-)")
        print("2. Mode 2: XXXX-XXXX-XXXX-XXXX (4x4 segments)")
        print("3. Exit")
        print("="*65)
        
        choice = input("Select mode (1-3): ").strip()
        
        if choice == '1':
            mode1_brute()
        elif choice == '2':
            mode2_brute()
        elif choice == '3':
            print("[+] Goodbye!")
            sys.exit(0)
        else:
            print("[-] Invalid option! Please select 1, 2, or 3.")

def main():
    banner()
    show_menu()

if __name__ == "__main__":
    main()