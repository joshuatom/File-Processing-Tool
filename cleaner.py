from file_reader import file_reader
def cleaner(val,titles,upper):
        step1={key:(value.strip() if isinstance(value,str) else value) 
                     for key,value in val.items()}
        step2={key:(value.title()  if key in titles and  isinstance(value,str)
                           else value.upper() if key in upper and isinstance(value,str)
                           else value)for key,value in step1.items() }
        step3={key:(None if value == "" else value) 
                     for key,value in step2.items()}
        return step3
def clean_records(rows, title_cols, upper_cols):
    for row in rows:
        yield cleaner(row, title_cols, upper_cols)
if __name__ == "__main__":
    rows = file_reader("csv_data.csv")
    
    for r in clean_records(rows, ["name"], ["department"]):
        print(r)


# def strip_space(val):
    
#             return{key:(value.strip() if isinstance(value,str) else value) 
#                      for key,value in val.items()}
            
            
# def capitalization(val,titles,upper):
            
#               return {key:(value.title()  if key in titles and  isinstance(value,str)
#                            else value.upper() if key in upper and isinstance(value,str)
#                            else value)for key,value in val.items() }
        
# def none(val):
    
#             return{key:(value if value != None else None) 
#                      for key,value in val.items()}
                


# with open("student.json","r")as file:
#         cl =json.load(file)
# for stu in cl:
#         print(cleaner(stu,["name"],["department"]))
#         # print(none(capitalization(strip_space(stu),["name"],["department"])))