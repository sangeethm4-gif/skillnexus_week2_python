import json

with open ("student.json", "r") as file:
    data=json.load(file)

print("Student details")
print("---------------")

print("Name:",data["name"])
print("Age:",data["age"])
print("Course:",data["course"])
print("Marks:",data["marks"])
print("City:",data["city"])
