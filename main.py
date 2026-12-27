import os, shutil
os.makedirs("/output", exist_ok=True)
# revision: verify embedded HD asset size before copy, never clear output dir
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
assert 0 < os.path.getsize(src) <= 1048576
shutil.copyfile(src, "/output/entry.png")
print(os.path.getsize("/output/entry.png"))
