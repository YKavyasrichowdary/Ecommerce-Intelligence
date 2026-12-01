# Power BI DAX measures

Assumed table name is shown in the measure references.

```DAX
Total Revenue = SUM(Sales[Revenue])
Total Profit = SUM(Sales[Profit])
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
Units Sold = SUM(Sales[Quantity])
Average Order Value = DIVIDE([Total Revenue],[Total Orders])
Profit Margin = DIVIDE([Total Profit],[Total Revenue])
```
