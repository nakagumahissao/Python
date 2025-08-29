import csv
import os
import shutil

def main():
    categ_files = {}
    with open("Categories_Files.csv", "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            category = row[0].strip()
            filename = row[1].strip()
            categ_files[filename] = category

    filelocation = r"C:\Users\nakag_l8pjkkk\Downloads\102flowers\jpg"
    destination = r"C:\Users\nakag_l8pjkkk\Documents\Projects\Python\src\images"

    with open("log.txt", "w+t") as file:
        for filename, category in categ_files.items():  # use .items()
            newfolder = os.path.join(destination, category)
            try:
                os.makedirs(newfolder, exist_ok=True)       # create subfolder
            except:
                file.write("Failed to create folder '" + newfolder + "'\n")

            originalfile = os.path.join(filelocation, filename + ".jpg")
            destinationfile = os.path.join(newfolder, filename + ".jpg")
            print("Copying... " + originalfile + " to " + destinationfile)
            try:
                shutil.copy(originalfile, destinationfile)
            except:
                file.write("Failed to copy " + originalfile + "\n")

if __name__ == "__main__":
    main()
