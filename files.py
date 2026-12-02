# Introduction to Files

# File access permissions
# r - read only
# w - write to file. If the file doesn't exist it will be created for you.
# If the file does exist, any existing information is discarded.
# a - append. THis will write information beginning at the end of a file.


# Goal: Write user data to a file. Let's ask the user for a bunch of nouns.
# The user will state that they are finished by typing the word "quit."

SENTINEL = "quit"

fd = open("nouns.txt", 'w')

user_input = input("Please enter a noun (quit if finished): ").lower()
while user_input != SENTINEL:
    fd.write(user_input+"\n")
    user_input = input("Please enter a noun (quit if finished): ")
    user_input = user_input.lower()

fd.close()

print("\n\n\n")

file_read = open("nouns.txt", 'r')

for line in file_read:
    print(line.strip())

file_read.close()