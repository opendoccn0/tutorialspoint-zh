# SAS - 合并数据集

---

可以根据特定的公共变量合并多个 SAS 数据集以给出单个数据集。这是使用 `MERGE` 语句和 `BY` 语句完成的。合并数据集中的观测值总数通常小于原始数据集中的观测值总数。这是因为当公共变量的值匹配时，两个数据集的变量将合并为一条记录。

下面给出了合并数据集的两个先决条件 -

*   输入数据集必须至少有一个要合并的公共变量。
*   输入数据集必须按将用于合并的公共变量进行排序。

### 句法

SAS 中 `MERGE` 和 `BY` 语句的基本语法是 -

```
MERGE Data-Set 1 Data-Set 2
BY Common Variable
```

以下是所使用参数的描述 -

*   `Data-set1,Data-set2` 是依次写入的数据集名称。
*   `公共变量` 是数据集将根据其匹配值进行合并的变量。

## 数据合并

让我们借助示例来了解数据合并。

### 例子

考虑两个 SAS 数据集，一个包含包含姓名和工资的员工 ID，另一个包含包含员工 ID 和部门的员工 ID。在这种情况下，为了获取每个员工的完整信息，我们可以合并这两个数据集。最终数据集仍将对每位员工进行一个观察，但它将包含工资和部门变量。

```
# Data set 1	
ID NAME SALARY	
1 Rick 623.3		 
2 Dan 515.2 		
3 Mike 611.5 		
4 Ryan 729.1 
5 Gary 843.25 
6 Tusar 578.6 
7 Pranab 632.8 
8 Rasmi 722.5 

# Data set 2
ID DEPT
1 IT 
2 OPS
3 IT 
4 HR 
5 FIN 
6 IT 
7 OPS
8 FIN 

# Merged data set
ID NAME SALARY DEPT	
1 Rick 623.3	IT 		 
2 Dan 515.2 	OPS	
3 Mike 611.5 	IT 	
4 Ryan 729.1    HR 
5 Gary 843.25   FIN 
6 Tusar 578.6   IT 
7 Pranab 632.8  OPS
8 Rasmi 722.5   FIN 
```

上述结果是通过以下代码实现的，其中在 `BY` 语句中使用公共变量 (`ID`)。请注意，两个数据集中的观测值已在 `ID` 列中排序。

```
DATA SALARY; 
   INPUT empid name $ salary  ; 
DATALINES; 
1 Rick 623.3		 
2 Dan 515.2 		
3 Mike 611.5 		
4 Ryan 729.1 
5 Gary 843.25 
6 Tusar 578.6 
7 Pranab 632.8 
8 Rasmi 722.5 
;
RUN; 
DATA DEPT; 
   INPUT empid dEPT $ ; 
DATALINES; 
1 IT 
2 OPS
3 IT 
4 HR 
5 FIN 
6 IT 
7 OPS
8 FIN 
;
RUN; 
DATA All_details;
MERGE SALARY DEPT;
BY (empid);
RUN;
PROC PRINT DATA = All_details; 
RUN;  
```

## 匹配列中缺少值

在某些情况下，数据集之间的公共变量的某些值可能不匹配。在这种情况下，数据集仍会合并，但结果中会给出缺失值。

### 例子

考虑工资数据集中缺少员工 `ID` 3 以及数据集 `DEPT` 中缺少员工 `ID` 6 的情况。当应用上面的代码时，我们得到下面的结果。

```
ID NAME SALARY DEPT	
1 Rick 623.3	IT 		 
2 Dan 515.2 	OPS	
3 .		.		IT
4 Ryan 729.1    HR 
5 Gary 843.25   FIN 
6 Tusar 578.6   .
7 Pranab 632.8  OPS
8 Rasmi 722.5   FIN 
```

## 仅合并匹配项

为了避免结果中出现缺失值，我们可以考虑仅保留具有公共变量匹配值的观测值。这是通过使用 `IN` 语句来实现的。SAS 程序的 `merge` 语句需要更改。

### 例子

在下面的示例中，`IN =` 值仅保留数据集 `SALARY` 和 `DEPT` 中的值匹配的观测值。

```
DATA All_details;
MERGE SALARY(IN = a) DEPT(IN = b);
BY (empid);
IF a = 1 and b = 1;
RUN;
PROC PRINT DATA = All_details; 
RUN;  
```

执行上述更改部分的 SAS 程序后，我们得到以下输出。

```
1 Rick 623.3	IT 		 
2 Dan 515.2 	OPS	
4 Ryan 729.1    HR 
5 Gary 843.25   FIN 
7 Pranab 632.8  OPS
8 Rasmi 722.5   FIN 
```