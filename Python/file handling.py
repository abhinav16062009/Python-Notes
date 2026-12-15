# a -> append (will overwrite the file but a will append the data to the file)
# r -> read  (need file to be accessed otherwise shows error)
# w -> write  (if file not exist then it will create a new file)
# x -> create  (if file exist then it will show error)

# a= open("data.txt", "w")
# a.write("Hello, this is a test file.\n")
# a.close()

# a=open("data.txt", "a")
# a.write("Appending a new line to the file.\n")
# a.close()

# a=open("data.txt", "r")
# b=a.read()  --> ( reads the entire content of the file)
# c=a.readline(n) --> (reads the first line of the file for n number of times)
# d=a.readlines() --> (reads all the lines of the file and returns them as a list)

# a.tell()  --> (returns the current position of the file pointer)
# a.seek(0)  --> (moves the file pointer to the specified position, in this case, the beginning of the file)



