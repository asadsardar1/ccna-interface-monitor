def check_interfaces(file_path):
    print("=== Interface State Monitor ===")
    print(f"Scanning '{file_path}' for Layer 2 issues...\n")
    
    try:
        with open(file_path, 'r') as file:
            for line in file:
                # Clean up whitespace and ignore the header or empty lines
                line = line.strip()
                if line.startswith("Interface") or not line:
                    continue

                # Split the line into a list of words
                parts = line.split()
                
                # Ensure the line has enough data to parse
                if len(parts) >= 4:
                    interface_name = parts[0]
                    
                    # The protocol and status are always at the end of the line
                    protocol = parts[-1].lower()
                    status = parts[-2].lower()

                    # Handle the edge case of "administratively down" (which is two words)
                    if status == "down" and parts[-3].lower() == "administratively":
                        status = "administratively down"

                    # Trigger the alert for Up/Down states
                    if status == "up" and protocol == "down":
                        print(f"[!] ALERT: {interface_name} is UP / DOWN.")
                        print(f"    Troubleshooting Tip: Check for encapsulation mismatches, clock rate issues, or keepalive failures on {interface_name}.\n")

    except FileNotFoundError:
        print(f"Error: Could not find the file '{file_path}'. Please ensure it is in the same directory.")

if __name__ == "__main__":
    check_interfaces("sh_ip_int_brief.txt")