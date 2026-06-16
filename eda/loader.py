import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class Dataloader:
    #Loading the datasets
    def __init__(self,path):
        self.path=path

    def load(self):
        try:
            self.df=pd.read_csv(self.path,encoding='latin1')
            print("File loaded successfully")
            return self.df
        
        except:
            print("Error while loading")

   