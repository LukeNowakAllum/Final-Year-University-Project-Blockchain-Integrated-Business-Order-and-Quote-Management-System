import csv

def loginProcessing(Username,PassWord):
    
    with open("Data/LoginDetails.csv","r") as file:
        Reader =csv.DictReader(file)
        for row in Reader:
            if row["username"]==Username and row["password"]== PassWord:
                return row["authority"]
        return False

