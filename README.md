
### Linear Regression on Housing Data

This script demonstrates how to perform simple linear regression using Python, pandas, and scikit-learn. It loads housing data from a JSON file, splits the data into training and testing sets, trains a linear regression model to predict house prices based on square footage, and evaluates the model's performance.

**Key steps:**
- Load data from `practice.json` using pandas.
- Extract "SquareFeet" as the feature and "Price" as the target variable.
- Split the data into training and testing sets (80% train, 20% test).
- Train a scikit-learn `LinearRegression` model on the training data.
- Predict prices for the test set and print the results.
- Print the R² score for the training data to assess model fit.
- Visualize the training data with a scatter plot and save it as `plot.png`.

This workflow provides a foundation for applying linear regression to real-world datasets using Python's data science ecosystem.
