import csv
import json
list=[]
with open("csv_data.csv","r") as file:
      reader=csv.DictReader(file)
      data=[]
      for row in reader:
            data.append(row)
with open("student.json","w",encoding="utf-8")as file:
      json.dump(data,file,indent=4)
      # print(reader.fieldnames)
      # for i in reader:    
      #     list.append(i["name","marks"])
      # for i in range(len(list)):
      #      if len(list[i]) < 5 :
      #        print(list[i])
      #      else:
      #          pass