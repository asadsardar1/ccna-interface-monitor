# Router Interface Monitor (Automated Parsing)

## Objective
A Python automation script designed to parse raw Cisco IOS `show ip interface brief` outputs and automatically detect interfaces experiencing Layer 2 failures (Up/Down state). 

## Technical Skills Highlighted
* **File I/O:** Safely opening and reading log files line-by-line.
* **String Manipulation:** Using string splitting and negative indexing to dynamically extract status and protocol data regardless of variable whitespace.
* **Edge-Case Handling:** Logic explicitly designed to differentiate between physical failures, data-link failures, and `administratively down` intentional states.

## Usage
Ensure `sh_ip_int_brief.txt` is in the same directory and run:
```bash
python interface_monitor.py