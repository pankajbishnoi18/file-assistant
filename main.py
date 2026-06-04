from commands import commands,execute_command
from ui import welcome_message,goodbye_message
print(welcome_message())
while True:
    print(commands)
    key=input("enter command sir:")
    if key=="3":
        print(goodbye_message())
        break
    print(execute_command(key))
    
