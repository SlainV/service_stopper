"""
Check if service is running
    yes - offer to end
    no - offer to start
start/stop the service
wait and confirm whether it was started
"""

import win32serviceutil
import time
import os

if (win32serviceutil.QueryServiceStatus("BNPagent")[1]) == 4:
    print("Service running. Should I stop it?")
    choice = int(input("[1] Yes | [2] No\n"))
    if choice == 1:
        win32serviceutil.StopService("BNPagent")
        print("Stopping:", end="")
        while win32serviceutil.QueryServiceStatus("BNPagent")[1] == 4:
            print(".", end="")
            time.sleep(1)
        print("\nStopping UI element:")
        os.system("taskkill /f /im bncsaui.exe")

elif (win32serviceutil.QueryServiceStatus("BNPagent")[1]) == 1:
    print("Service is not running. Should I start it?")
    choice = int(input("[1] Yes | [2] No\n"))
    if choice == 1:
        win32serviceutil.StartService("BNPagent")
        print("Starting", end="")
        while win32serviceutil.QueryServiceStatus("BNPagent")[1] == 4:
            print(".", end="")
            time.sleep(1)
        print()
    elif choice == 2:
        print("Checking to close running UI element.")
        os.system("taskkill /f /im bncsaui.exe")
        

"""
Service codes:
1: Not running
2: Start pending
3: Stop pending
4: Running    
"""