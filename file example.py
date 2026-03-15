try:
    fd = open("text.txt")
    print("text is open")
    content = fd.read()
    print(content)
    fd.close()
    print("text is closed")
except FileNotFoundError:
    print("file not found")


# a safer way is to read the file line by line
with open("text.txt", "a") as fd:
    for line in fd:
        line = line.upper()
        #print(line, end="")
        #print(line.strip())
