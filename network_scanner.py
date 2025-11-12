#!/usr/bin/env python3
"""
Network Scanner Project
Students: [Linea, Linus, Mattias Lavsund, Magnus]
Date: [20-10-2025]

Notes:
- To test the program: scanme.nmap.org, localhost, IP-address.
- Example ports: 22 (open), 21 (closed), 33 (non-existent/unreachable)
"""
import ipaddress # Helps validate ip format
import socket #
import sys
import datetime

with open("results.txt", "a") as file: 
    file.write("") # 
# Open results.txt in append mode and immediately write an empty string to
# ensure the file exists. Using 'a' will add logs to the file; it will
# append. If you intend to clear the file each run, replace 'a' with 'w'.

def is_port_open(host: str, port: int, timeout: float = 1.0) -> bool:
    #Return true if port is open, else false
    #This function creates a TCP socket, sets a timeout and attempts
    #to connect. The socket is automatically closed when context manager (with) exits.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: 
        s.settimeout(timeout)
        try:
            s.connect((host, port)) # Successful connect implies port is open.
            return True
        except (socket.timeout, ConnectionRefusedError, OSError):
            # If a timeout, a connection refusal, or other socket error
            # occurs, consider the port closed or unreachable.
            return False
        

def validate_host(prompt: str = "Host to scan (IP or hostname): ") -> str:
    # Prompt until a valid IP address or hostname is provided; return the host.
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Input cannot be empty.")
            continue

        try:
            # Check if it’s a valid IPv4 or IPv6
            ipaddress.ip_address(user_input)
            return user_input  # valid IP
        except ValueError:
            # Not a valid IP — try resolving as hostname
            try:
                socket.gethostbyname(user_input)
                return user_input  # valid hostname
            except socket.gaierror: # if input is a invalid format
                print("Invalid host. Please enter a valid IP address or hostname (e.g. 192.168.1.1 or localhost).") 

def get_service_name(port: int) -> str:
    # Attempt to map a port number to a known service name.
    # Uses the system service name database (getservbyport). If the port is
    # not registered, returns the string "unkown".
    try:
        return socket.getservbyport(port)
    except OSError: # Means it cannot find any value
        return "unknown"
    
def log_result(port: int, service: str, is_open: bool):
    # Write the scan result to a file. 
    with open("results.txt", "a") as file:  # Open in append mode
        status = "open" if is_open else "closed" # If is_open is true the its open otherwise its closed
        file.write(f"Port {port} is {status}. Service: {service}. Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

def scan_single_port(host: str):
    # Prompt the user for a single port and scan it on the given host.
    # The function logs the result and prints a status message.
    # The user input is converted to an int. 
    
    port = int(input("Enter the port number to be scanned: "))
    is_open = is_port_open(host, port)
    service = get_service_name(port)
    status = "open" if is_open else "closed"
    light_status = "🟢" if is_open else "🔴"
    log_result(port, service, is_open)  # Log the result

    print(f"{light_status} Port {port} is {status}. Service: {service}.")
    
    print("results have been saved in results.txt")
    

def scan_multi_ports(host: str, start_port: int, end_port: int):
    # Scan a range of ports between start_port and end_port. 
    for port in range(start_port, end_port + 1):
        is_open = is_port_open(host, port)
        service = get_service_name(port)
        status = "open" if is_open else "closed"
        light_status = "🟢" if is_open else "🔴"
        log_result(port, service, is_open)  # Log the result

        print(f"{light_status} Port {port} is {status}. Service: {service}.")
        
    
    print("Results have been saved in results.txt")

# User interface
# if __name__ == "__main__": # Valfri att använda men används om man ska använda andra moduler/importer
host = validate_host("Host to scan(ip or hostname, default localhost) or localhost: ")
print("\n")
while True:
    try:
        choice = int(input("(1)scan a single port or (2)scan multiple ports?: "))
    
        if choice == 1:
            scan_single_port(host)
            break
        elif choice == 2:
            start_port = int(input("Enter start port number: "))
            end_port = int(input("Enter end port number: "))
            scan_multi_ports(host, start_port, end_port)
            break
        else:
            print("That is not valid input.") 
    except ValueError:
        print("Invalid choice. Please enter 1 or 2.")   