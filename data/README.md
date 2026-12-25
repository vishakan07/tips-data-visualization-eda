# Tips Dataset (Seaborn Built-in)

This project uses the built-in **`tips`** dataset provided by the Seaborn library.

## Why no CSV file is stored here
- The assignment requires using `sns.load_dataset("tips")`.
- Loading from Seaborn keeps the project reproducible and avoids manual download steps.

## Dataset Source
- Seaborn data repository (loaded via `seaborn.load_dataset`)

## Columns
- `total_bill` (numeric): Total restaurant bill in USD
- `tip` (numeric): Tip amount in USD
- `sex` (categorical): Payer sex (`Male`, `Female`)
- `smoker` (categorical): Whether party included smokers (`Yes`, `No`)
- `day` (categorical): Day of week (`Thur`, `Fri`, `Sat`, `Sun`)
- `time` (categorical): Meal time (`Lunch`, `Dinner`)
- `size` (numeric): Party size (number of people)

## How to load the dataset
```python
import seaborn as sns
df = sns.load_dataset("tips")
```
