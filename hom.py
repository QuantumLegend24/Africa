import pandas as pd
import numpy as np
import matplotlib.pyplot as mp
import plotly
import plotly.express as px
import plotly.graph_objects as go

data=pd.read_csv("/Users/Tanishq/Desktop/Datascience/LESSON12CAP/pip.csv")

data=data[["region_name","region_code","country_name","country_code","reporting_year","poverty_line","headcount","poverty_gap","poverty_severity","watts","mean","median","gini"]]
data.columns=("Region","Region_code","Country","Code","Year","Poverty_line","Headcount","Gap","Severity","Watts","Mean","Median","Gini")

data["Country"].fillna(value="",inplace=True)

top10_headcount=pd.DataFrame(data.groupby("Country")["Headcount"].mean().nlargest(10).sort_values(ascending=False))
print(top10_headcount)
print(top10_headcount.index)

fig1=px.scatter(top10_headcount,x=top10_headcount.index,y="Headcount",size="Headcount",size_max=120,color=top10_headcount.index,title="Top 10 Countries by Headcount")
fig1.write_html("Fig1.html",auto_open=True)