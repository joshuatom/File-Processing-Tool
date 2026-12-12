# import csv
# import pathlib as path
# import json
# def file_reader(path):
#       data=[]
#       with open(path,newline="",encoding="utf-8-sig") as file:
#             d=csv.DictReader(file)
            
#             for i in d:
#                data.append(i)
#       with open("read_file.json","w",encoding="utf-8-sig") as file:
#             json.dump(data,file,indent=4)
#       return data 
# file_reader("csv_data.csv")
import csv

def file_reader(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            yield row