

import json
import os
from app.logs.logger import log_error

class Data:

    
    def read(self, file):

        

        try:

            if not os.path.exists(file):
                return []

            with open(file, "r") as f:
                data = json.load(f)

            return data

        except Exception as e:

            log_error(e)

            return []


    def write(self, file, data):

       

        try:

            with open(file, "w") as f:
                json.dump(data, f, indent=4)

        except Exception as e:

            log_error(e)











































































