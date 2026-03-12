#FILE HANDLING
#Python allows you to open, read, write, and append files with simple commands.
#Reading from a File
with open("data.txt", "r") as f:
    content = f.read()      # Read entire file
    print(content)
#with → automatically closes the file when done
#f.read() → reads the whole file
#f.readline() → reads one line
#f.readlines() → reads all lines into a list

#Writing to a File
with open("data.txt", "w") as f:
    f.write("Hello World\n")
    f.write("Python is awesome!")

#"w" → overwrites existing content

#"a" → appends at the end

#Iterating Line by Line
with open("data.txt") as f:
    for line in f:
        print(line.strip())  # strip() removes \n
