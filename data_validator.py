import json
from jsonschema import Draft202012Validator
def converter(value,expected):
    if expected == "integer":
        return int(value)
    elif expected=="number":
        return float(value)
    elif expected=="string":
        return str(value)
    elif expected=="boolean":
         if value.lower()=="true":
             return True
         elif value.lower()=="false":
             return False
         else:
            print("data type unknown")
    return value
            
with open("json_schema.json","r")as file:
    schema=json.load(file)
with open("student.json","r") as file:
    data=json.load(file)
validate=Draft202012Validator(schema)
properties =schema["properties"]
for stu in data:
    try:
           for field,value in stu.items():
              if field in properties:
                 expected=properties[field] ["type"] 
                 stu[field]=converter(value,expected)
           er=list(validate.iter_errors(stu))
           if er:
                print("invalid",stu["name"])
                for error in er:
                  print("reason",error.message)
           else:
              print("valid",stu["name"])
    except (ValueError, TypeError) as error:

        print("Conversion failed:", stu.get("name", "Unknown"))
        print("Reason:", error)


