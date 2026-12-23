import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\python\python_data analysis\project3clean.csv")
gender_counts=df["gender"].value_counts()
print(gender_counts)

# gender distribution
plt.figure(figsize=(7,6))
bars1=plt.bar(gender_counts.index,gender_counts.values,color=["blue","red","yellow"])
plt.title("GENDER DISTRIBUTION",fontweight="bold")
plt.xlabel("gender",fontweight="bold")
plt.ylabel("number of patients",fontweight="bold")
plt.bar_label(bars1,fontweight="bold",padding=3,fontsize=10)
plt.xticks(fontweight='bold')
plt.savefig("gender distribution.png",dpi=300,bbox_inches="tight")


plt.show()

# age distribution
age_data=df["age"].dropna()
plt.figure(figsize=(7,6))
plt.hist(age_data,bins=10,edgecolor="black")
plt.title("PATIENT AGE DISTRIBUTION",fontweight="bold",fontsize=12)
plt.ylabel("Patient Numbers",fontweight="bold")
plt.xlabel("AGE",fontweight="bold")
plt.xticks(fontweight='bold')
plt.savefig("age distribution.png",dpi=300,bbox_inches="tight")
plt.show()

# distribution by state
state=df["state"].value_counts()
plt.figure(figsize=(8,6))
bars2=plt.bar(state.index,state.values,color=["red","green","blue"])
plt.title("PATIENT DISTRIBUTION BY STATE",fontweight="bold",fontsize=12)
plt.xlabel("STATE",fontweight="bold",fontsize=12)
plt.ylabel("PATIENT_NUMBER",fontweight="bold")
plt.bar_label(bars2,fontweight="bold",padding=3,fontsize=10)
plt.xticks(fontweight='bold')
plt.savefig("state distribution.png",dpi=300,bbox_inches="tight")
plt.show()

# distribution by city
city_count=df["city"].value_counts().head(10)
plt.figure(figsize=(7,6))
bars3=plt.bar(city_count.index,city_count.values)
plt.title("PATIENT DISTRIBUTION IN TOP 10 CITIES ",fontweight="bold",fontsize=12)
plt.xlabel("CITIES",fontweight="bold",fontsize=12)
plt.ylabel("PATIENT_NUMBER",fontweight="bold")
plt.bar_label(bars3,fontweight="bold",padding=3,fontsize=10)
plt.xticks(rotation=45,fontweight='bold')
plt.tight_layout()
plt.savefig("city distribution.png",dpi=300,bbox_inches="tight")
plt.show()

# distribution by blood group
blood_group=df["blood_group"].value_counts()
plt.figure(figsize=(7,6))
bars4=plt.bar(blood_group.index,blood_group.values,color="red")
plt.title("PATIENT DISTRIBUTION BY BLOOD GROUP ",fontweight="bold",fontsize=12)
plt.xlabel("BLOOD GROUPS",fontweight="bold",fontsize=12)
plt.ylabel("PATIENT_NUMBER",fontweight="bold")
plt.bar_label(bars4,fontweight="bold",padding=3,fontsize=10)
plt.xticks(rotation=45,fontweight='bold',fontsize=10)
plt.tight_layout()
plt.savefig("blood group distribution.png",dpi=300,bbox_inches="tight")
plt.show()


# distribution by insurance status
x=df["insurance_status"].value_counts()
plt.figure(figsize=(7,5))
plt.pie(x.values,labels=x.index,autopct="%1.1f%%",startangle=90)
plt.title("INSURANCE STATUS DISTRIBUTION",fontweight="bold",fontsize=15)
plt.savefig("insurance status distribution.png",dpi=300,bbox_inches="tight")
plt.show()

# distribution by year
df["registration_date"]=pd.to_datetime(df["registration_date"])
plt.figure(figsize=(7,5))
year=df["registration_date"].dt.year.value_counts().sort_index()
plt.plot(year.index,year.values,marker="o",linewidth=2)
plt.ylabel("Number of patients",fontweight="bold")
plt.xlabel("Year",fontweight="bold")
plt.title("YEAR WISE PATIENT DISTRIBUTION" ,fontweight="bold")
plt.savefig("year-wise distribution.png",dpi=300,bbox_inches="tight")
plt.show()