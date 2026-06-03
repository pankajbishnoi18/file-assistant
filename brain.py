from treemaker import final_tree
        
def count_files(node):
    if node.children==[]:
        return 1
    count=0
    for child in node.children:
        count+=count_files(child)
    return count

def store_files(node):#         it is printing folders(as list) in a list  length of this l is number of subfolder of 
                               # test folder but not total number of folder
    
    if node.children==[]:
         return node
    l=[]
    for child in node.children:
        l.append(store_files(child))
    return l
def all_files(node):   #   tryng to store alll files in a single list 
    k=[]
    l=store_files(node)
    for i in l:
      if isinstance(i,list):




def count_folders(node):
   return len(store_files(node))
print(store_files(final_tree()))