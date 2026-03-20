import os

def shutdown():
    user_input = input("Do you really want to shut down the computer? (yes/no): ")
    
    if user_input.lower() == "yes":
        os.system("shutdown /s /t 0") 
    else:
        print("Shutdown cancelled.")


shutdown()