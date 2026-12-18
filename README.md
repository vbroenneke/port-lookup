# Port Lookup CLI

A simple Python command-line tool for looking up common network ports and their security notes, built while studying for CompTIA A+.

## Features
- Looks up 12 common ports (20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389) with short security context
- Runs in a loop until you enter `0` to quit
- Handles invalid input (non-numbers and unknown ports) cleanly without crashing

## Usage
Run the script with Python 3:

```bash
py port_lookup.py
'''

Enter a port number when prompted, or 0 to exit.
