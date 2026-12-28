# make.fun entry
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('I survived a hundred drizzles for you, but nobody warned me about sideways rain and a meeting you were already late for, so I folded — literally — under the pressure.')
