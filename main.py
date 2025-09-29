import pandas as pd
from sklearn import linear_model,model_selection
import matplotlib.pyplot as plt
df=pd.read_json("practice.json")
x=df["SquareFeet"]
y=df["Price"]
x_train,x_test,y_train,y_test=model_selection.train_test_split(x,y,test_size=0.2,random_state=1)
model = linear_model.LinearRegression()
x_train=x_train.values.reshape(-1,1)
model.fit(x_train,y_train)
x_test=x_test.values.reshape(-1,1)
print(x_test)
print(model.predict(x_test))
print(y_test)
print("Train R^2",model.score(x_train,y_train))
plt.scatter(x_train,y_train)
plt.xlabel("SquareFeet")
plt.ylabel("Price")
plt.title("Training data of SquareFeet vs Price")
plt.savefig("plot.png")
