import os
import shutil
import datetime
import json
import time
import hashlib  #hashes
import random   #hashes salt
import string   #hashes salt random caracters

"""
errorcodes:
    mostly based of https/http
    https://en.wikipedia.org/wiki/List_of_HTTP_status_codes
    
    my codes
    none
    
    code info
    430:
        used when a request was deemed malicious like trying to escape folders
    
"""

db_dir = "storage"
db_backup_dir = f"{db_dir}_backups"
users_folder = f"{db_dir}/users"



class internal:
    def hash(to_hash:str):
        
        # Generate a random salt (16 characters of letters and digits)
        salt = random.choices(string.ascii_letters + string.digits, k=16)
        #combine password and hash
        to_hash_with_salt = to_hash+salt
        
        hashed = hashlib.sha256(to_hash_with_salt.encode("utf-8")).hexdigest()    #create an irreversable hash of the password
        #create hash json
        
        hashed_json = {"password_hash": hashed, "salt": salt}
        
        return hashed #return hashed stuff

    def safe_path_join(base_path:str, exstra_path:str):
        #get requested path , WARNING NOT SAFE YET NOT SCANNED
        requested_path = os.path.abspath(os.path.join(base_path, exstra_path))  #thx copilot
        
        #validate safe path
        if not (requested_path.startswith(base_path)):     #thx copilot
            raise ValueError(430) # do not return data
            return
        #
        return requested_path
    
    #thx ai
    def safe_note_path(username, note_name):
        base_path = os.path.abspath(os.path.join("storage", "users", username, "notes"))
        requested_path = os.path.abspath(os.path.join(base_path, note_name))

        # Check if requested path is inside the user's notes folder
        if not requested_path.startswith(base_path):
            print(f"user: {username} tryed to get out of notes storage with note name {note_name} but got blocked \n full path: {requested_path}")
            raise ValueError("Access denied: invalid note path") #cansel request

            return   #cansel exstra
        
        return requested_path

class db:
    
    def create():
        #create db
        #global variables
        global db_dir
        global users_folder
        
        os.makedirs(db_dir) #create db root

        os.makedirs(f"{users_folder}")   #users folder
        
    def backup():
        #create backup of db
        global db_dir
        num_reached = False
        num = 0
        while num_reached == False:
            if os.path.exists(f"{db_backup_dir}/{num}") == False:    #backup_num found
                num_reached = True
            if os.path.exists(f"{db_backup_dir}/{num}") == True:    #backup_num not found add 1 to num
                num = num+1
        
        shutil.copytree(db_dir, f"{db_backup_dir}/{num}")
        
        #get time as json
        now = datetime.datetime.now()
        time_data = {
            "year": now.strftime("%Y"),
            "month": now.strftime("%m"),   # numeric month, zero-padded
            "day": now.strftime("%d"),
            "hour": now.strftime("%H"),
            "minute": now.strftime("%M"),
            "second": now.strftime("%S")
        }

        with open(os.path.join(f"{db_backup_dir}/{num}", "date.json"), "w", encoding="utf-8") as f:
            json.dump(time_data, f, ensure_ascii=False, indent=4)
    
    
    class data:
        pass    
    class users:
    
        def make_user(password, username):
            
            #get global users folder
            global users_folder
            #get local user folder
            user_folder = f"{users_folder}/{username}"
            
            
            #test if user already exists
            if os.path.exists(user_folder) == True:
                print(f"tryed to create")
                return
            
            #create user folder
            os.makedirs(user_folder)
            #make user folder sub folders like notes etc
            os.makedirs(f"{user_folder}/notes")
            os.makedirs(f"{user_folder}/settings")
            os.makedirs(f"{user_folder}/info")
            
            #create created time json
            with open(f"{user_folder}/info/create_time.json", "w") as f:
                #get time as json
                now = datetime.datetime.now()
                time_data = {
                "year": now.strftime("%Y"),
                "month": now.strftime("%m"),   # numeric month, zero-padded
                "day": now.strftime("%d"),
                "hour": now.strftime("%H"),
                "minute": now.strftime("%M"),
                "second": now.strftime("%S")
                }
                
                #write json data
                json.dump(time_data, f, ensure_ascii=False, indent=4)
                    
                    






if os.path.exists(db_dir) == False:
    print("creating db")
    db.create()
    db.users.make_user("password", "user1")
    db.users.make_user("password", "user2")

time.sleep(1)
db.users.make_user("password", "user2")

print("creating backup")
db.backup()