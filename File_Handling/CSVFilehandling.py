import csv

#4.reading with reader
f=open("Employees.csv","r")
reader = csv.reader(f)
print(reader)
print("________________________")
data=list(reader)
print(data)
print("-----------------------")
for row in data:
    #print(row)
    for x in row:
        print(x," ",end="")
    print()
f.close()


#3.reading with dictreader object
# f=open("Countries.csv","r")
# r=csv.DictReader(f)
# print(r)
# print("------------------------------")
# for row in r:
#     print(row["Country"],"----------",row["Capital"])
# f.close()


#2.using dictwriter object
# f=open("Countries.csv","w",newline="")
# myfield=["Country","Capital"]
# w=csv.DictWriter(f,fieldnames=myfield)
# w.writeheader()
# w.writerow({'Country':'US','Capital':'Washington'})
# w.writerow({'Country':'India','Capital':'New Delhi'})
# f.close()
#

#1.using writer object
# f=open("Employees.csv","w",newline="")
# w=csv.writer(f)
# w.writerow(["Empid","Empname","Salary"])
# w.writerow([101,"Tom",30000])
# w.writerow([102,"Jack",35000])
# f.close()