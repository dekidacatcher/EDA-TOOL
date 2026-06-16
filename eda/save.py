import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class Save:
    def __init__(self,df):
        self.df=df
    #Saving the Plotted figures
    def output(self,Img_name):
        plt.savefig(f"C:/codihhing/Lessons/EDA-TOOL/outputs/{Img_name}.png",dpi=300,bbox_inches="tight")

    #Saving the cleaned Data
    def Final(self,File_name):
        self.df.to_excel(f"C:/codihhing/Lessons/EDA-TOOL/outputs/{File_name}.xlsx")