import pandas as pd

df=pd.read_csv(r"C:\python\python_data analysis\project3raw.csv")
df_clean=df.copy()
# print(df_clean)



col=["insurance_status","gender","city","state"]
df_clean[col]=df_clean[col].apply(lambda x:x.str.strip().str.title())

df_clean["registration_date"]=pd.to_datetime(df_clean["registration_date"],format="%Y-%m-%d",errors="raise")
print(df["age"].unique())


df_clean["age"]=df_clean["age"].astype("Int64")

df_clean["state"]=df_clean["state"].fillna("Unknown")
df_clean["gender"]=df_clean["gender"].fillna("Unknown")
df_clean["city"]=df_clean["city"].fillna("Unknown")
df_clean["blood_group"]=df_clean["blood_group"].fillna("Unknown")
df_clean["insurance_provider"]=df_clean["insurance_provider"].fillna("Unknown")
print(df_clean.isnull().sum())
df_clean.info()
for uni in df_clean.select_dtypes(include=["object","string"]).columns:
    print(f"--{uni}--")
    print(df_clean[uni].unique()) 
print(df_clean.duplicated().sum())
print(df_clean["age"].describe())
df_clean.to_csv("project3clean.csv",index=False)