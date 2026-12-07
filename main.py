import os
line = "In 200 metres, make a U-turn, then another U-turn. I am not lost, I am just giving the roundabout a second chance."
out = "/output/entry.txt" if os.path.isdir("/output") else "/tmp/gps-test-output/entry.txt"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(line)
print(line)