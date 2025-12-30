import os
import hashlib
import time
import argparse
import sys

# Constants
BASELINE_FILE = "baseline.txt"

def calculate_file_hash(filepath):
    """
    Calculates the SHA-256 hash of a file.
    Reads the file in chunks to handle large files efficiently.
    """
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        return None

def create_baseline(target_dir):
    """
    Scans the target directory, calculates hashes for all files,
    and saves them to the baseline.txt file.
    """
    print(f"[*] Calculating baseline for directory: {target_dir}")
    
    if not os.path.exists(target_dir):
        print(f"[!] Error: Target directory '{target_dir}' does not exist.")
        sys.exit(1)

    with open(BASELINE_FILE, "w") as f:
        for root, dirs, files in os.walk(target_dir):
            for file in files:
                filepath = os.path.join(root, file)
                file_hash = calculate_file_hash(filepath)
                if file_hash:
                    f.write(f"{filepath}|{file_hash}\n")
    
    print(f"[*] Baseline created successfully: {BASELINE_FILE}")

def monitor_integrity(target_dir):
    """
    Continuously monitors the target directory.
    Compares current file hashes against the loaded baseline.
    """
    print(f"[*] Loading baseline from: {BASELINE_FILE}")
    
    if not os.path.exists(BASELINE_FILE):
        print("[!] Error: Baseline file not found. Run in 'init' mode first.")
        sys.exit(1)

    baseline_db = {}
    with open(BASELINE_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) == 2:
                baseline_db[parts[0]] = parts[1]

    print(f"[*] Monitoring started on: {target_dir} (Press Ctrl+C to stop)")
    print("-" * 50)

    try:
        while True:
            time.sleep(1) 
            
            current_files_state = {}
            for root, dirs, files in os.walk(target_dir):
                for file in files:
                    filepath = os.path.join(root, file)
                    file_hash = calculate_file_hash(filepath)
                    if file_hash:
                        current_files_state[filepath] = file_hash

            # Check for NEW files and MODIFIED files
            for filepath, current_hash in current_files_state.items():
                if filepath not in baseline_db:
                    print(f"[!] NEW FILE DETECTED: {filepath}")
                    # Update internal db to avoid repeated alerts
                    baseline_db[filepath] = current_hash 
                else:
                    if baseline_db[filepath] != current_hash:
                        print(f"[⚠] FILE MODIFIED: {filepath}")
                        baseline_db[filepath] = current_hash

            # Note: We iterate over a copy of keys to avoid runtime errors during deletion
            for filepath in list(baseline_db.keys()):
                if filepath not in current_files_state:
                    print(f"[X] FILE DELETED: {filepath}")
                    del baseline_db[filepath]

    except KeyboardInterrupt:
        print("\n[*] Monitoring stopped.")

def main():
    parser = argparse.ArgumentParser(description="PyFIM - File Integrity Monitor")
    parser.add_argument("-m", "--mode", choices=["init", "monitor"], required=True, help="Mode of operation: 'init' to create baseline, 'monitor' to start watching.")
    parser.add_argument("-d", "--directory", required=True, help="Target directory to monitor.")
    
    args = parser.parse_args()

    if args.mode == "init":
        create_baseline(args.directory)
    elif args.mode == "monitor":
        monitor_integrity(args.directory)

if __name__ == "__main__":
    main()