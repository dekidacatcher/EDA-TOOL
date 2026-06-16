import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class Visualize:
    def __init__(self,df):
        self.df=df

    def fare_plot(self):
        sns.histplot(self.df["Fare"],bins=20)
        

    def survived_plot(self):
        sns.countplot(x=self.df["Survived"],data=self.df,hue="Sex")
        plt.xticks([0,1],["Dead","Alive"])
        

    def port_vs_fare(self):
        sns.barplot(x=self.df["Embarked"],y=self.df["Fare"],data=self.df,hue="Sex")
        