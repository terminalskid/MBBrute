import itertools
import string
import subprocess

def generate_keys(length=4, groups=4):
    characters = string.ascii_uppercase + string.digits
    for key in itertools.product(characters, repeat=length):
        group = ''.join(key)
        if groups > 1:
            for rest in generate_keys(length, groups-1):
                yield group + '-' + rest
        else:
            yield group

def test_key(key):
    # Command to activate Malwarebytes with the given key
    command = f'mwcmd.exe /key {key}'

    try:
        print(f"Testing key: {key}")
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        print(f"Result for key {key}: {result.stdout}")
        if 'success' in result.stdout.lower():
            return True
        else:
            return False
    except Exception as e:
        print(f"Error testing key {key}: {e}")
        return False

def brute_force_keys(length=4, groups=4):
    for key in generate_keys(length, groups):
        if test_key(key):
            print(f"Valid key found: {key}")
            return key
    print("No valid key found.")
    return None

# Example usage: start brute-forcing keys matching the structure
valid_key = brute_force_keys(4, 4)