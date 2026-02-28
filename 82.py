import pandas as pd 

df = pd.read_csv("student_performance_ml.csv")
print(df.head())
print(df.tail())

print("shape: ",df.shape)
print("columns:",df.columns)

print(df.dtypes)

print("total students :",len(df))

print("passed students:",len(df[df['FinalResult']==1]))
print("failed students :",len(df[df['FinalResult']==0]))

print("average studyhours:",df['StudyHours'].mean())
print("average attendance :",df['Attendance'].mean())
print("max previous score :",df['PreviousScore'].max())
print("min sleepovers:",df['SleepHours'].min())

result_counts=df['FinalResult'].value_counts()
print(result_counts)

print(df['FinalResult'].value_counts(normalize=True)*100)

print(df.groupby('FinalResult')['StudyHours'].mean())
print(df.groupby('FinalResult')['Attendance'].mean())

import matplotlib.pyplot as plt

plt.hist(df['StudyHours'],bins=10)
plt.title("distribution of study hours ")
plt.xlabel("studyhours")
plt.ylabel("frequency")
plt.show()

plt.scatter(df[df['FinalResult']==1]['StudyHours'],
            df[df['FinalResult']==1]['PreviousScore'],
            label='Pass')

plt.scatter(df[df['FinalResult']==0]['StudyHours'],
            df[df['FinalResult']==0]['PreviousScore'],
            label='Fail')

plt.xlabel("StudyHours")
plt.ylabel("PreviousScore")
plt.legend()
plt.show()

plt.boxplot(df['Attendance'])
plt.title("Boxplot of Attendance")
plt.show()