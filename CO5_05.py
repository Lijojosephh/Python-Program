import csv

data = [{"ID":101,"Name":"Lijo","Grade":"A"},
        {"ID":102,"Name":"Agney","Grade":"A"},
        {"ID":103,"Name":"Aman","Grade":"A"}]
        

with open("studentsdata.csv","w",newline="")as file:

    writter= csv.DictWriter(file,fieldnames=["ID","Name","Grade"])
    writter.writeheader()
    writter.writerows(data)

with open("studentsdata.csv","r")as file:
    rows=csv.reader(file)
    for i in file:
        print(i)
     