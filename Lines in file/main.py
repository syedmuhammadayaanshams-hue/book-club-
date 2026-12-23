

File = open('codingal.txt', 'r')
counter = 0


content = File.read()
    

    Colist = content.split("/n")

    for i in Colist:
        if  i:
            Counter += 1

            print("This is the number of lines in this file")
            print(Counter)