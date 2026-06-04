from treemaker import final_tree
from brain import store_files,store_folders,list_folder,cwd
from ui import goodbye_message
from pathlib import Path
commands={
    1:"search and read any file",
    2:"list files in any folder",
    3:"shut down the bot"
}
def execute_command(key):
    if key=="1":
        name=(input("enter file name:"))
        print("----------------------------------------------------------------------------------------------------------")
        if name in store_files():
            p=cwd(name).resolve()

            content=p.read_text()
            return content
        else:
            return ("file not found")
    elif key=="2":
        name=(input("enter folder name:"))
        if name in store_folders():
            return list_folder(final_tree(),name)
            
        else:
            return ("no such folder")
    
        


        
