from treemaker import final_tree
commands={
    1:"search and read any file",
    2:"list files in any folder",
    3:"shut down the bot"
}
def execute_command(key,node):
    if key=="1":
        name=input("enter file name:")
        k=all_files(node)
        p=Path(f"{name}")
        if name in tree:
            content=p.read_text() 
            return content
        else:
            return f"{name } not found check if suffix or filename is correct"
    if key=="2":
        

