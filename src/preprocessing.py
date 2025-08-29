import scipy.io
import numpy as np
import io
import csv

def main():
    # Load the labels from the .mat file
    labels_data = scipy.io.loadmat('imagelabels.mat')
    labels = labels_data['labels'].flatten()

    count = 1

    # Creates a file and save it as .csv file
    with open("category_image.csv", "w") as file:                   
        for label in labels:
            fileName = "image_" + ("0" * (5 - len(str(count)))) + str(count)
            file.write(str(label - 1) + ", " + fileName + "\n")
            count += 1 
        
if __name__ == "__main__":
    main()