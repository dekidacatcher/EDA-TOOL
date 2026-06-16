import pandas as pd

class Cleaner:

    def __init__(self,df):
        self.df=df

    #Checking the missing values 
    def missing_values(self):
        print(self.df.isnull().sum())
        print()

    #Cleaning
    def age_clean(self):
        self.df["Age"]=self.df["Age"].fillna(round(self.df["Age"].mean())).astype(int)

    def cabin_clean(self):
        self.df["Cabin"]=self.df["Cabin"].fillna("Unknown")

    def embarked_clean(self):
        self.df["Embarked"]=self.df["Embarked"].fillna(self.df["Embarked"].mode()[0])

    #checking the column after cleaning
    def check(self,Column):
        print("After cleaning the column")
        print(f"{Column}:{self.df[Column].isnull().sum()}")


    #Checking the duplicate rows
    def duplicate(self):
        print(self.df[self.df.duplicated()])