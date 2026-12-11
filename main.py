import os

ENTRY = "Restart required: we could have done this overnight, but we waited for your 40 unsaved tabs and 4-minutes-to-presentation panic; 'Later' buys 10. We reopen 3 tabs wrong."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
