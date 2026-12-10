LINE = "Read the error message twice before you touch anything: the first read says what broke, the second says what the human actually wanted."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
