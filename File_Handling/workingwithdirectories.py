import os
# print(os.getcwd())
# print("----------------------")

#7.walk

for dirpath,dirname,filenames in os.walk('.'):
    print(dirpath)
    print(dirname)
    print(filenames)
    print("-----------------------")

#6.copy

# os.popen('copy Test1.txt Test2.txt')

#5.listdirectory
#print(os.listdir("."))
#print(os.listdir("c:/PythonOct26/Fortune"))

#4.rename
# os.rename("Vaishali","Manali")

#3.remove directory

#os.rmdir("Vaishali/Python")
#os.removedirs("Mydir/Myfiles")



#2.changedirectory
# os.chdir("C:\PythonMarch264to6")
# print(os.getcwd())
# print("__________________________")
# os.chdir("C:\PythonOct26")
# print(os.getcwd())
# print("__________________________")
# f=open("Test1.txt","r")
# d=f.read()
# print(d)
# f.close()

#1.create directory
#os.mkdir("Vaishali")
#os.makedirs("Vaishali/Python")
#os.makedirs("Fortune/Dango")
#os.mkdir("Fortune/Python")
#os.makedirs("Mydir/Myfiles")