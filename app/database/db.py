

import json
import os
from app.logs.logger import log_error

class Data:

    """ye data ke name se class hai"""

    def read(self, file):

        """ye read ke name se function hai"""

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

        """ye write ke name se function hai"""

        try:

            with open(file, "w") as f:
                json.dump(data, f, indent=4)

        except Exception as e:

            log_error(e)











































































