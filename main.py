from eda.loader import Dataloader   
from eda.analyze import Analyzer
from eda.cleaner import Cleaner
from eda.visualizer import Visualize
from eda.save import Save


import pandas as pd
import matplotlib.pyplot as plt


pd.set_option('display.max_columns', None)

data=Dataloader("C:/codihhing/Lessons/Titanic-Dataset.csv")
df=data.load()

analyze=Analyzer(df)
cleaner=Cleaner(df)
visualize=Visualize(df)
save=Save(df)

#Checking the datasets
analyze.info()

#Checking the rows and columns of the dataset
analyze.order()

#Checking the missing values
cleaner.missing_values()


#Cleaning the age column
cleaner.age_clean()
#Checking
cleaner.check("Age")


#Cleaning the cabin column
cleaner.cabin_clean()
#Checking
cleaner.check("Cabin")

#Cleaning the embarked column
cleaner.embarked_clean()
#Checking
cleaner.check("Embarked")


#Checking the columns again
cleaner.missing_values()


#Checking the duplicates
cleaner.duplicate()  #No duplicates


#PLotting and Saving
visualize.fare_plot()
save.output("Fare_count")
plt.show()

visualize.survived_plot()
save.output("survived_plot")
plt.show()

visualize.port_vs_fare()
save.output("Port vs Fare")
plt.show()

#Saving the data
save.Final("Titanic")