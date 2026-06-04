from treemaker import final_tree
from pathlib import Path

def store_folders_files():
    test=Path("test folder")
    file=[]
    folder=['test folder']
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

def list_folder(node,name):
    if node.value==name:
       return  node
    for child in node.children:
       k= list_folder(child,name)
       if k is not None:
        return k
    return None

def cwd(name):
    if name=="test folder":
        return name
    else:
        f=Path("test folder")
        for i in f.rglob("*"):
          if i.name==name:
             return i
def cwd(name):
    if name=="test folder":
        return Path(name)
    else:
        f=Path("test folder")
        for i in f.rglob("*"):
          if i.name==name:
             return i

def summarize(node,d,folder,l):
    p=Path(node)
    for i in p.rglob("*"):
        if i.is_file():
            d[i.suffix]=d.get(i.suffix,0)+1
        else:
            folder+=1
            l.add(i.name)
    return folder,d,l


        




# def subtree(node,l):
#     l.append(node.value)
#     for i in node.children:
#         subtree(child,l)
#     return l
