import numpy
import pandas
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

input_data = pandas.read_csv("data/dataset.csv")

X = input_data["vector"].apply(lambda s: [float(x) for x in str(s).split(",")])
X = numpy.vstack(X.values)
y = input_data["real_count"].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeRegressor(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = root_mean_squared_error(y_test, y_pred)

print("MAE: ", mae)
print("RMSE: ", rmse)

for i in range(20):
    real = y_test[i]
    predicted = y_pred[i]
    diff = abs(real - predicted)
    print(f"Line {i + 1}: real = {real}, predicted = {predicted:.1f}, difference = {diff:.1f}")

#baseline (80/20)
#MAE:  468.41368313885704
#RMSE:  777.7373128649305

#experiment (99/1)
#MAE:  452.78451590983786
#RMSE:  760.4129177572134
