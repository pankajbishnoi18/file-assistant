from pathlib import Path

class Node:
    def __init__(self,value,children=None):
        self.value=value
        self.children=children if children else []
    def __repr__(self):
       
        if self.children==[]:
            return f"{self.value}"
        else:
            return f"{self.value}---{self.children}---"
def tree_maker(path):
    node=Node(path.name)
    if path.is_dir():
        for child in path.iterdir():
            node.children.append(tree_maker(child))
    return node

def final_tree():
    root=tree_maker(Path("test folder"))
    return root

def cwd(name):
    f=Path("test folder")
    for i in f.rglob("*"):
        if i.name==name:
            return i
print(cwd("d.py"))

