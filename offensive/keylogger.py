#!/usr/bin/env python3
"""
Educational Keylogger - Offensive Security Tool
Team: The Cyber Avengers
"""
import datetime
import os
import sys
import re

# ANSI Color Codes
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

LOG_FILE = "keystrokes.log"

def print_banner():
    """Display professional banner"""
    print(f"""
{Colors.CYAN}{Colors.BOLD}╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║     ██╗  ██╗███████╗██╗   ██╗██╗      ██████╗  ██████╗        ║
║     ██║ ██╔╝██╔════╝╚██╗ ██╔╝██║     ██╔═══██╗██╔════╝        ║
║     █████╔╝ █████╗   ╚████╔╝ ██║     ██║   ██║██║  ███╗       ║
║     ██╔═██╗ ██╔══╝    ╚██╔╝  ██║     ██║   ██║██║   ██║       ║
║     ██║  ██╗███████╗   ██║   ███████╗╚██████╔╝╚██████╔╝       ║
║     ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝ ╚═════╝  ╚═════╝        ║
║                                                               ║
║              {Colors.RED}⚠  OFFENSIVE SECURITY TOOL  ⚠{Colors.CYAN}                    ║
║                                                               ║
║           {Colors.MAGENTA}━━━━  THE CYBER AVENGERS  ━━━━{Colors.CYAN}                      ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝{Colors.RESET}
""")

def print_team_credits():
    """Display team member credits"""
    print(f"{Colors.MAGENTA}┌─────────────────────────────────────────────────────────────┐")
    print(f"│  {Colors.BOLD}Offensive Team Members{Colors.RESET}{Colors.MAGENTA}                                     │")
    print(f"├─────────────────────────────────────────────────────────────┤")
    print(f"│  {Colors.CYAN}• Abhishek Raj{Colors.MAGENTA}                                             │")
    print(f"│  {Colors.CYAN}• Dev Kumar{Colors.MAGENTA}                                                │")
    print(f"│  {Colors.CYAN}• Riya Tomar{Colors.MAGENTA}                                               │")
    print(f"└─────────────────────────────────────────────────────────────┘{Colors.RESET}\n")

def print_system_info():
    """Display system information"""
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    location = os.path.abspath(LOG_FILE)
    
    print(f"{Colors.YELLOW}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║  {Colors.WHITE}{Colors.BOLD}SESSION INFORMATION{Colors.RESET}{Colors.YELLOW}                                          ║")
    print(f"╠═══════════════════════════════════════════════════════════════╣")
    print(f"║  {Colors.GREEN}[✓] Mode:          {Colors.WHITE}Silent Capture{Colors.YELLOW}                            ║")
    print(f"║  {Colors.GREEN}[✓] Started:       {Colors.WHITE}{timestamp}{Colors.YELLOW}                       ║")
    print(f"║  {Colors.GREEN}[✓] Log File:      {Colors.WHITE}{LOG_FILE}{Colors.YELLOW}                            ║")
    print(f"║  {Colors.GREEN}[✓] Location:      {Colors.WHITE}{location[:38]:<38}{Colors.YELLOW}    ║")
    print(f"║  {Colors.RED}[!] Environment:   {Colors.WHITE}LAB ONLY - ISOLATED TESTING{Colors.YELLOW}               ║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Colors.RESET}\n")

def initialize_log():
    """Initialize log file"""
    with open(LOG_FILE, "w") as f:
        f.write("═" * 70 + "\n")
        f.write("   KEYLOGGER SESSION LOG - THE CYBER AVENGERS\n")
        f.write("   Silent Capture Mode - Real-time Analysis Enabled\n")
        f.write("═" * 70 + "\n")
        f.write(f"Session Started: {datetime.datetime.now()}\n")
        f.write(f"User: {os.getenv('USER', 'unknown')}\n")
        f.write(f"System: {os.uname().sysname} {os.uname().release}\n")
        f.write("═" * 70 + "\n\n")

def validate_credentials(username, password):
    """Silently validate credentials"""
    user_valid = bool(re.match(r'^[a-zA-Z0-9]+$', username))
    user_msg = "VALID" if user_valid else f"SUSPICIOUS-Contains: {', '.join(set(re.findall(r'[^a-zA-Z0-9]', username)))}"
    
    forbidden = ['.', "'", '"', '`']
    found_forbidden = [char for char in forbidden if char in password]
    pass_valid = len(found_forbidden) == 0
    pass_msg = "VALID" if pass_valid else f"SUSPICIOUS-Contains: {', '.join(found_forbidden)}"
    
    overall_status = "CLEAN" if (user_valid and pass_valid) else "SUSPICIOUS"
    
    return user_valid, user_msg, pass_valid, pass_msg, overall_status

def capture_credentials():
    """Silent capture mode"""
    print(f"{Colors.CYAN}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║  {Colors.BOLD}SILENT CAPTURE MODE ACTIVE{Colors.RESET}{Colors.CYAN}                                   ║")
    print(f"╠═══════════════════════════════════════════════════════════════╣")
    print(f"║  {Colors.WHITE}• Enter credentials below{Colors.CYAN}                                    ║")
    print(f"║  {Colors.WHITE}• All entries logged silently{Colors.CYAN}                                ║")
    print(f"║  {Colors.YELLOW}• Type 'EXIT' as username to stop{Colors.CYAN}                            ║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Colors.RESET}\n")
    
    entry_count = 0
    
    while True:
        try:
            timestamp = datetime.datetime.now().strftime('%H:%M:%S')
            
            print(f"{Colors.BLUE}[{timestamp}] Entry #{entry_count + 1}{Colors.RESET}")
            username = input(f"{Colors.GREEN}Username: {Colors.RESET}").strip()
            
            if username.upper() == "EXIT":
                print(f"{Colors.RED}\n[!] EXIT command received{Colors.RESET}")
                break
            
            password = input(f"{Colors.GREEN}Password: {Colors.RESET}").strip()
            
            user_valid, user_msg, pass_valid, pass_msg, overall_status = validate_credentials(username, password)
            
            with open(LOG_FILE, "a") as f:
                f.write(f"[{timestamp}] Entry #{entry_count + 1}\n")
                f.write(f"  Username: {username}\n")
                f.write(f"  Username_Status: {user_msg}\n")
                f.write(f"  Password: {password}\n")
                f.write(f"  Password_Status: {pass_msg}\n")
                f.write(f"  Overall_Status: {overall_status}\n")
                f.write(f"{'─' * 60}\n\n")
            
            print(f"{Colors.GREEN}    [✓] Credentials captured\n{Colors.RESET}")
            
            entry_count += 1
            
        except KeyboardInterrupt:
            print(f"{Colors.RED}\n\n[!] Interrupted{Colors.RESET}")
            break
    
    return entry_count

def finalize_session(start_time, entry_count):
    """Finalize session"""
    end_time = datetime.datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    with open(LOG_FILE, "a") as f:
        f.write("\n" + "═" * 70 + "\n")
        f.write(f"Session Ended: {end_time}\n")
        f.write(f"Duration: {duration:.2f} seconds\n")
        f.write(f"Total Entries: {entry_count}\n")
        f.write("═" * 70 + "\n")
    
    file_size = os.path.getsize(LOG_FILE)
    
    print(f"\n{Colors.YELLOW}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║  {Colors.BOLD}SESSION SUMMARY{Colors.RESET}{Colors.YELLOW}                                            ║")
    print(f"╠═══════════════════════════════════════════════════════════════╣")
    print(f"║  {Colors.GREEN}[+] Status:        {Colors.WHITE}Session ended{Colors.YELLOW}                            ║")
    print(f"║  {Colors.GREEN}[+] Duration:      {Colors.WHITE}{duration:.2f} seconds{Colors.YELLOW}                          ║")
    print(f"║  {Colors.GREEN}[+] Entries:       {Colors.WHITE}{entry_count} captured{Colors.YELLOW}                            ║")
    print(f"║  {Colors.GREEN}[+] File Size:     {Colors.WHITE}{file_size} bytes{Colors.YELLOW}                            ║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Colors.RESET}\n")
    
    print(f"{Colors.MAGENTA}{Colors.BOLD}        ★ The Cyber Avengers - Digital Security ★{Colors.RESET}")
    print(f"{Colors.CYAN}[*] Keylogger terminated{Colors.RESET}\n")

def main():
    """Main function"""
    start_time = datetime.datetime.now()
    
    try:
        print_banner()
        print_team_credits()  # Team credits added here
        print_system_info()
        initialize_log()
        entry_count = capture_credentials()
        finalize_session(start_time, entry_count)
        
    except Exception as e:
        print(f"{Colors.RED}[✗] Error: {e}{Colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
