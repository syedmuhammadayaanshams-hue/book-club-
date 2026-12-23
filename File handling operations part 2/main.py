File_read = open('Codingal.txt','r')
print("File in read mode -")
print(File_read.read())
File_read.close()
 

File_write = open('codingal.txt', 'w')
  
File_write.write("File in write mode ....")
File_write.write("Hi i am Penguin. I am 1 yr. Old")
File_write.close()


File_append = open('codingal.txt', 'a')

File_append.write("/n File in append mode")
File_append.write("Hi i am Penguin. I am 1 yr. Old")
File_append.close()