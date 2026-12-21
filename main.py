import os

ENTRY = "I didn't knock it over — I merely tapped it, and it chose drama, gravity, and the floor over staying where you so carelessly left it, on my table."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
