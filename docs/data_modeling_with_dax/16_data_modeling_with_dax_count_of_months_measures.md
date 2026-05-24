# 月份计数措施

* * *

您可以创建可用于创建人数度量和人均成本度量的月数度量。这些度量对“财务月份”列的不同值进行计数，其中“财务数据”表中的“实际”列/“预算”列/“预测”列具有非零值。这是必需的，因为财务数据表的实际列中包含零值，并且在计算人数和人均成本时要排除这些行。

### 创建实际月份计数度量

您可以创建实际月份计数度量，如下所示 -

*CountOfActualMonths:=CALCULATE(DISTINCTCOUNT('FinanceData' [财政月份]),'Finance Data'[实际]<>0)*

### 创建预算月份度量计数

您可以创建预算月份计数度量，如下所示 -

*CountOfBudgetMonths:=CALCULATE(DISTINCTCOUNT('FinanceData' [财政月份]),'Finance Data'[预算]<>0)*

### 创建预测月份计数度量

您可以创建预测月份计数度量，如下所示 -

*CountOfForecastMonths:=CALCULATE(DISTINCTCOUNT('FinanceData' [财政月份]),'Finance Data'[预测]<>0)*