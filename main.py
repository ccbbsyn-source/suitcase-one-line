import os

line = "You sat on me to close me, flew me home, and left me by the door for a week. The souvenirs are still inside. So am I."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
