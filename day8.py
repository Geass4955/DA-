# File Handaling 

# File Handaling flow
# Open the file => open(file_path, opening_mode)
# opening mode => r , w, a 
# Operation perform 
# close the file 

# If file is opened in read mode, and the file doesnot exist 
# It gives an error 
# file = open("abc.txt", 'r')
# content = file.read()
# file.close()
# print(content)

file = open("abc.txt", "w")
# We can only write string or JSON in file 
# If file is opened in write 
# If a file is opened in write mode but file doesnot exist,
# It erases the previous content and only writes the new content.
file.write("Avinash Yadav")
file.close()

file = open("abc3.txt","a")
# If a file is opened in append mode but file doesnot exist,
# It creates a new file 
# If a file 
file.write("Avinash Yadav.")
file.close()