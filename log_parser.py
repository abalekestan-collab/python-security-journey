# This function reads a log file and looks for "ERROR" lines
def analyze_log(file_name):
    try:
        # Try to open the file
        with open(file_name, "r") as log_file:
            lines = log_file.readlines()
            
            error_count = 0
            print(f"\n--- Scanning {file_name} ---")
            
            # Loop through every line in the file
            for line in lines:
                # If the word ERROR is in the line, print it
                if "ERROR" in line:
                    error_count += 1
                    print("Found issue: " + line.strip())
            
            # This print is OUTSIDE the for loop, but INSIDE the try block
            print(f"Scan complete. Total errors found: {error_count}")
            
    # If the file doesn't exist, catch the error safely
    except FileNotFoundError:
        print(f"\nError: The file '{file_name}' does not exist.")
        
    # If you don't have permission to read the file, catch the error safely
    except PermissionError:
        print(f"\nError: You do not have permission to read '{file_name}'.")

# --- Main Program ---

# 1. Let's create a fake log file to test it
with open("server.log", "w") as f:
    f.write("INFO: User logged in\n")
    f.write("ERROR: Failed password for root\n")
    f.write("INFO: User logged out\n")
    f.write("ERROR: Malware signature detected\n")
    f.write("INFO: System check complete\n")

# 2. Run the analyzer on the real file
analyze_log("server.log")

# 3. Test the error handling (this file doesn't exist)
analyze_log("missing_file.log")