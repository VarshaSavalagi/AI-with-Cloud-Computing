# House Price Predictor

## Assignment Details

**Assignment Name:** House Price Predictor

## Objective

To build a Linear Regression model that predicts house prices based on house area and test the model using new input values.

## Problem Statement

Create a Machine Learning model that:

* Loads a house price dataset
* Trains a Linear Regression model
* Predicts house prices for new houses
* Evaluates the relationship between area and price

## Technologies Used

* Python 3
* Pandas
* Scikit-Learn
* Linear Regression

## Dataset Description

| Area (sq.ft) | Price (₹) |
| ------------ | --------- |
| 500          | 1,000,000 |
| 750          | 1,500,000 |
| 1000         | 2,000,000 |
| ...          | ...       |
| 3000         | 6,000,000 |

## Machine Learning Workflow

### Feature (Input)

```text
Area
```

### Label (Output)

```text
Price
```

### Model Used

```text
Linear Regression
```

## Sample Output

```text
New House Area: 1800 sq.ft
Predicted House Price: ₹3,600,000
```

## How Linear Regression Works

Linear Regression finds the best-fit line between input and output variables.

The model learns:

```text
Price = m × Area + c
```

where:

* m = slope (coefficient)
* c = intercept

and uses this equation to make predictions.

## Program Output

![alt text](<Screenshot 2026-06-03 213856.png>)

## Learning Outcome

Through this assignment, I learned:

* How to train a Machine Learning model
* How Linear Regression works
* How to separate features and labels
* How predictions are generated
* Basic concepts of supervised learning

## Conclusion

This assignment demonstrates the implementation of Linear Regression for predictive analytics. The model successfully learns the relationship between house area and price and can estimate prices for unseen data.
