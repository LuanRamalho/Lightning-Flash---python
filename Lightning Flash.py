import time
import os
import random

for _ in range(12):
    flash = " " * random.randint(0, 30) + "⚡"
    print(flash)
    time.sleep(0.15)
    os.system("cls" if os.name == "nt" else "clear")

input()