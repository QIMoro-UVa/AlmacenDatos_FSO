import pandas as pd

lista = ["uno","dos","tres"]

data=[[1,["x", "y"]], [2,["z"]], [4, lista]]

df=pd.DataFrame(data, columns=["a", "b"])

lst=df.b[2]
for x in lst:
    print (x)