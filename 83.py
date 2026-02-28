import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

df = pd.read_csv('student_performance_ml.csv')
X=df[['StudyHours','Attendance','PreviousScore','SleepHours']]
Y=df['FinalResult']

X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)

model=DecisionTreeClassifier()
model.fit(X_train,Y_train)
Y_pred=model.predict(X_test)
compare=pd.DataFrame({'Actual':Y_test,'Predicted':Y_pred})
print("---prediction vs actual---")
print(compare.head())

acc=accuracy_score(Y_test,Y_pred)
print("Accuracy:",acc)

cm=confusion_matrix(Y_test,Y_pred)
disp=ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=model.classes_)
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix")
plt.show()

train_acc = accuracy_score(Y_train, model.predict(X_train))
test_acc = accuracy_score(Y_test, Y_pred)
print(f"\nTraining Accuracy: {train_acc*100:.2f}%")
print(f"Testing Accuracy: {test_acc*100:.2f}%")

query_student = [[6, 85, 66, 7, 7]]
prediction = model.predict(query_student)

print("\n--- Final Conclusion ---")
if prediction[0] == 1:
    print("The student is predicted to PASS.")
else:
    print("The student is predicted to FAIL.")