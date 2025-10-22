import os


def safe_path_join(base_path:str, exstra_path:str):
    #get requested path , WARNING NOT SAFE YET NOT SCANNED
    base_path = os.path.abspath(base_path)
    
    requested_path = os.path.abspath(os.path.join(base_path, exstra_path))  #thx copilot
    print(f"not validated path is {requested_path}")
    #validate safe path
    if not (requested_path.startswith(base_path)):     #thx copilot
        raise ValueError(430) # do not return data
        return
    #
    
    return requested_path


print(safe_path_join("storage/users/user1/notes", "../../../hello.json"))