# PAL WEEK 13 
# THURSDAY
# PENGUINS EXPLORATION WITH LIBRARIES 

# This example requires you to use multiple libraries together.
# You may not explicitly call each alias, but make sure the libraries are imported. 

import seaborn as sns    
import pandas as pd       
import numpy as np   
import matplotlib.pyplot as plt     # Use this for the bonus question if you want to try visualizations

if __name__ == "__main__":
    # Load the penguins dataset from seaborn
    penguins = sns.load_dataset("penguins")

    # Print the first 5 rows of the dataset and the shape of the dataset.
    print(f"{penguins.head()}")
    print(f"Original Shape: {penguins.shape}")

    # TODO: Are there any missing values? 

    # TODO: Remove rows with missing values and print the new shape of the dataset.

    # TODO: Convert body mass from grams to kilograms and create a new column in the dataset.
    # HINT: 1 kilogram = 1000 grams

    # TODO: Which penguin is the heaviest? 

    print(f"The heaviest penguin is from the ______ species, weighing ____ kg!")

    # TODO: Find and print the average body mass (kg) for each species. 


    # TODO: BONUS - Create a bar chart showing the average body mass for each species.
 
