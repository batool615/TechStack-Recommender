import os,pandas as pd
from datetime import datetime
FILE="data/search_history.csv"
def save_history(skills,recommendation):
    os.makedirs("data",exist_ok=True)
    if os.path.exists(FILE):
        df=pd.read_csv(FILE)
    else:
        df=pd.DataFrame(columns=["Date","Skills","Recommendation"])
    df.loc[len(df)]=[datetime.now().strftime("%Y-%m-%d %H:%M"),skills,recommendation]
    df.to_csv(FILE,index=False)
