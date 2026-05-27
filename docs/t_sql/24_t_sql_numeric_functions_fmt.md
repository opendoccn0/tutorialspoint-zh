# T-SQL - 数值函数

MS SQL Server 数值函数可应用于数值数据并返回数值数据。

以下是带有示例的数字函数列表。

## ABS()
绝对值将作为数值表达式的输出。

### 例子
以下查询将给出绝对值。
```sql
Select ABS(-22) 
```

## ACOS()
反余弦值将作为指定数值表达式的输出。

### 例子
以下查询将给出反余弦值 0。
```sql
Select ACOS(0) 
```

## ASIN()
反正弦值将作为指定数值表达式的输出。

### 例子
以下查询将给出反正弦值 0。
```sql
Select ASIN(0)
```

## ATAN()
反正切值将作为指定数值表达式的输出。

### 例子
以下查询将给出反正切值 0。
```sql
Select ATAN(0) 
```

## ATN2()
所有四个象限中的反正切值将作为指定数值表达式的输出。

### 例子
以下查询将给出所有四个象限中的反正切值 0。
```sql
Select ATN2(0, -1) 
```

考虑具有以下记录的`CUSTOMERS`表。
```
ID  NAME       AGE       ADDRESS             SALARY 
1   Ramesh     32        Ahmedabad           2000.00 
2   Khilan     25        Delhi               1500.00 
3   kaushik    23        Kota                2000.00 
4   Chaitali   25        Mumbai              6500.00 
5   Hardik     27        Bhopal              8500.00 
6   Komal      22        MP                  4500.00 
7   Muffy      24        Indore              10000.00 
```

## BETWEEN()
如果给定的两个表达式之间存在值，那么这些值将作为输出。

### 例子
以下查询将给出以下输出。
```sql
SELECT salary from customers where salary between 2000 and 8500
```

### 输出
```
salary 
2000.00 
2000.00 
6500.00 
8500.00 
4500.00
```

## MIN()
最小值将作为给定表达式的输出。

### 例子
以下查询将为客户表中给定的 `salary` 表达式提供“1500.00”。
```sql
Select MIN(salary)from CUSTOMERS
```

## MAX()
最大值将作为给定表达式的输出。

### 例子
以下查询将为客户表中给定的 `salary` 表达式提供“10000.00”。
```sql
Select MAX(salary)from CUSTOMERS
```

## SQRT()
给定数值表达式的平方根将作为输出。

### 例子
对于给定的 4 个数值表达式，以下查询将给出 2。
```sql
Select SQRT(4) 
```

## PI()
`PI` 值将作为输出。

### 例子
以下查询将给出 `PI` 值 3.14159265358979。
```sql
Select PI() 
```

## CEILING()
给定值将在四舍五入后作为输出，即下一个最高值。

### 例子
对于给定的 123.25 值，以下查询将给出 124。
```sql
Select CEILING(123.25) 
```

## FLOOR()
给定值将在四舍五入后作为输出，小于或等于表达式。

### 例子
对于给定的 123.25 值，以下查询将给出 123。
```sql
Select FLOOR(123.25) 
```

## LOG()
给定表达式的自然对数将作为输出。

### 例子
以下查询将为给定的 1 值提供 0。
```sql
Select LOG(1) 
```