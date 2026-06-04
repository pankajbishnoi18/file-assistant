from treemaker import final_tree
from brain import store_files,store_folders,list_folder,cwd,summarize
from ui import goodbye_message
from pathlib import Path
commands={
    1:"search and read any file",
    2:"list files in any folder",
    3:"shut down the bot",
    4:"summarize any folder"
}
def execute_command(key):
    if key=="1":
        name=(input("enter file name:"))
        print("----------------------------------------------------------------------------------------------------------")
        if name in store_files():
            p=cwd(name).resolve()
            try:
               content=p.read_text()
               return content
            except UnicodeDecodeError:
                return "binary file ,cant read it"

            
        else:
            return ("file not found sir")
    elif key=="2":
        name=(input("enter folder name:"))
        if name in store_folders():
            return list_folder(final_tree(),name)
            
        else:
            return ("no such folder sir")
    elif key=="4":
        name=input("type folder you mant me to summarize sir:")
        d={}
        l={name}
        folder=1
        if name in store_folders():
            node=cwd(name).resolve()

            s= summarize(node,d,folder,l)
            folder=s[0]
            d=s[1]
            l=s[2]
            print("here is the summary of this folder sir")
            for i in d.keys():
                if d[i]>1:
                   print(f"it have {d[i]} {i} files")
                   
                else:
                    print(f"it have {d[i]} {i} file")
            if sum(d.values())>1:
                return f"and all these files are in {folder} folders {l}" if folder>1 else f"and all these files are in  folder {l}"
            elif sum(d.values())==1:
                 return f"and this  file is in {folder} folders {l}(one of the folder is empty)" if folder>1 else f"and this file is in folder {l}"
            
        else:
            return "no such folder sir "
        
    else:
        return "enter valid command sir"

        
