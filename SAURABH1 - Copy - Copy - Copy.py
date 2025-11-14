import  pandas as pd
di={"name":["AHMED","SAURABH","GAURAV"],
    "roll_no":[1,2,3],
    "branch":["CSE","BSC","ECTE"]}
s1=pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
print(s1)
