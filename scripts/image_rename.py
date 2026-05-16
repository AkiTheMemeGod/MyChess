import os

for i in os.listdir("images"):
    if i.startswith("white"):
        os.rename(
            os.path.join("images", i),
            os.path.join("images", f"w{i[6:7].upper()}.bmp"),
        )