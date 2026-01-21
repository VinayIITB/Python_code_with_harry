# f=open("file.txt")
# read = f.readlines()
# print(read,type(read))
# f.close()

f=open("file.txt")
line=f.readline()
while(line):
    print(line)
    line=f.readline()

f.close()