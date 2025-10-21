import os
import shutil
import datetime
import json





db_dir = "storage"
db_backup_dir = f"{db_dir}_backups"



class db:
    
    def create():
        #create db
        global db_dir
        os.makedirs(db_dir)

        os.makedirs(f"{db_dir}/users")   #users folder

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
        class manager:
            def make_user():
                pass






if os.path.exists(db_dir) == False:
    db.create()

print("creating backup")
db.backup()