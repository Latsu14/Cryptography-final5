import hashlib, json, sys

def compute_hashes(path):
    with open(path, 'rb') as f:
        data = f.read()
    return {
        'SHA256': hashlib.sha256(data).hexdigest(),
        'SHA1': hashlib.sha1(data).hexdigest(),
        'MD5': hashlib.md5(data).hexdigest()
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hash_util.py <filename>")
        sys.exit(1)

    filename = sys.argv[1]
    hashes = compute_hashes(filename)

    with open("hashes.json", "w") as f:
        json.dump(hashes, f, indent=4)

    print(f"Hashes for {filename} saved in hashes.json")

# After generating tampered hashes
original_hashes = json.load(open("hashes.json"))
new_hashes = compute_hashes("tampered.txt")

if original_hashes["SHA256"] != new_hashes["SHA256"]:
    print("WARNING: File integrity check failed!")
else:
    print("Integrity check passed.")
