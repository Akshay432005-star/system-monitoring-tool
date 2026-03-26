import os
import platform
import datetime
import getpass

def main():
    print("---- SYSTEM INFO ----")
    
    # Current date & time
    now = datetime.datetime.now()
    print(f"Date & Time: {now.strftime('%Y-%m-%d %H:%M')}")
    
    # Hostname
    hostname = os.uname().nodename
    print(f"Hostname: {hostname}")
    
    # Python version
    print(f"Python Version: {platform.python_version()}")
    
    # List files in current directory
    files = os.listdir('.')
    print("Files in Directory:")
    for file in files:
        print(f"- {file}")
    
    # Count number of files
    print(f"Total Files: {len(files)}")
    
    # Current user
    user = getpass.getuser()
    print(f"Current User: {user}")
    
    # Accept user input
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
