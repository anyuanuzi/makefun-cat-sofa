import os
import shutil

base = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(base, "entry.png")
if not os.path.exists(src):
    src = os.path.join(os.getcwd(), "entry.png")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
