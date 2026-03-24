
import json
import datetime
import os

file_path = "app/database/errors.json"

def log_error(error):


    """ye log_error ke name se function hai"""

    data = {
        "time": str(datetime.datetime.now()),
        "error": str(error)
    }

    try:
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                errors = json.load(f)
        else:
            errors = []

        errors.append(data)

        with open(file_path, "w") as f:
            json.dump(errors, f, indent=4)

    except  Exception as e:


        print(e)

        
        












































































