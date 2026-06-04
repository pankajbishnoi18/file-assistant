from treemaker import final_tree
from pathlib import Path
        


def store_folders_files():
    test=Path("test folder")
    file=[]
    folder=[]
    for f in test.rglob("*"):
        if f.is_file():
            file.append(f.name)
        else:
            folder.append(f.stem)
    return file,folder
         
def store_files():
    k=store_folders_files()
    files=k[0]
    return files

def store_folders():
    k=store_folders_files()
    folders=k[1]
    return folders
  
def traverse(node,all_list=[]):
    all_list.append(node.value)
    for i in node.children:
        traverse(i,all_list)
    return all_list
def list_folder(node,name):
    
    
    if node.value==name:
       return  node
    for child in node.children:
       k= list_folder(child,name)
       if k is not None:
        return k
    return None
def cwd(name):
    f=Path("test folder")
    for i in f.rglob("*"):
        if i.name==name:
            return i
        

# def subtree(node,l):
#     l.append(node.value)
#     for i in node.children:
#         subtree(child,l)
#     return l
