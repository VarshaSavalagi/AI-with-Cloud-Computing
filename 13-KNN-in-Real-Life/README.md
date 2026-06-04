# KNN in Real Life

## Assignment Details

**Assignment Name:** KNN in Real Life

## Objective

To understand how the K-Nearest Neighbors (KNN) algorithm can be used in recommendation systems such as Netflix and create a simple similarity-based recommendation example.

## Problem Statement

Explain how Netflix-like recommendation systems work using KNN and demonstrate a small similarity example.

## Technologies Used

* Python 3
* Mathematical Distance Calculation

## What is KNN?

K-Nearest Neighbors (KNN) is a Machine Learning algorithm that finds the most similar data points based on distance.

In recommendation systems:

* Users with similar preferences are grouped together.
* Recommendations are generated based on similar users.
* Smaller distance indicates higher similarity.

## Example Scenario

Movie ratings from different users:

| User    | Movie A | Movie B | Movie C |
| ------- | ------- | ------- | ------- |
| Alice   | 5       | 4       | 5       |
| Bob     | 4       | 5       | 4       |
| Charlie | 1       | 2       | 1       |
| David   | 5       | 5       | 4       |

Target User:

```text
Alice
```

The system calculates similarity between Alice and other users.

The user with the smallest distance is considered the nearest neighbor.

## Sample Output

```text
Bob: Distance = 1.73
Charlie: Distance = 6.40
David: Distance = 1.41

Most Similar User:
David
```

## How Netflix Uses Similar Ideas

1. Collects viewing history and ratings.
2. Identifies users with similar preferences.
3. Finds nearest neighbors.
4. Recommends movies liked by similar users.
5. Continuously updates recommendations based on behavior.

## Program Output

![alt text](image.png)

## Learning Outcome

Through this assignment, I learned:

* The fundamentals of KNN
* How similarity is calculated using distance
* How recommendation systems work
* The role of nearest neighbors in predictions
* Real-world applications of KNN

## Conclusion

KNN is a simple yet powerful algorithm that can be used for recommendation systems. By identifying users with similar preferences, platforms such as Netflix can provide personalized recommendations and improve user experience.
