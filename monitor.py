import subprocess
import sys

print("Welcome to the wireless testing script")

def getCardinterface_Name():
    interface_name = input("Enter Card interface_name : ")
    return interface_name

def monitorMode(interface_name):
    kill_process = subprocess.run(
        ['sudo','airmon-ng','check','kill'],
         capture_output=True,
         text=True
         )
    mon_process = subprocess.run(
        ['sudo','airmon-ng','start',interface_name],
        capture_output=True,
        text=True
    )
    if mon_process.returncode !=0:
        print("Error : Falied to run airmon-ng check kill")
        print(f"Details:{mon_process.stderr}")
        
        print("Getting the card interface_name again")
        interface_name = getCardinterface_Name()
        monitorMode(interface_name)
        
        
if __name__ == "__main__":
    current_interface = getCardinterface_Name()
    monitorMode(current_interface)
    
