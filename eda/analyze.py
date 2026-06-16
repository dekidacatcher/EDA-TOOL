import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class Analyzer:
    def __init__(self,df):
        self.df=df

    def info(self):
        print(self.df.head())
        print(self.df.tail())
        print(self.df.info())

    def order(self):
        print(f"Shape:{self.df.shape}")
        print(f"Columns:{self.df.columns}")

    