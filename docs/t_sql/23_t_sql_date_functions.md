# T-SQL - 日期函数

* * *

以下是 MS SQL Server 中的日期函数列表。

## 获取日期()

它将返回当前日期和时间。

### 句法

上述函数的语法 -

```
GETDATE()

```

### 例子

以下查询将返回 MS SQL Server 中的当前日期和时间。

```
Select getdate() as currentdatetime

```

## 日期部分()

它将返回日期或时间的部分。

### 句法

上述函数的语法 -

```
DATEPART(datepart, datecolumnname)

```

### 例子

**示例 1** - 以下查询将返回 MS SQL Server 中当前日期的部分。

```
Select datepart(day, getdate()) as currentdate

```

**示例 2** - 以下查询将返回 MS SQL Server 中当前月份的部分内容。

```
Select datepart(month, getdate()) as currentmonth

```

## 日期添加()

它将通过添加或减去日期和时间间隔来显示日期和时间。

### 句法

上述函数的语法 -

```
DATEADD(datepart, number, datecolumnname)

```

### 例子

以下查询将返回 MS SQL Server 中当前日期和时间 10 天后的日期和时间。

```
Select dateadd(day, 10, getdate()) as after10daysdatetimefromcurrentdatetime 

```

## 日期差异()

它将显示两个日期之间的日期和时间。

### 句法

上述函数的语法 -

```
DATEDIFF(datepart, startdate, enddate)

```

### 例子

以下查询将返回 MS SQL Server 中 2015-11-16 和 2015-11-11 日期之间的小时差。

```
Select datediff(hour, 2015-11-16, 2015-11-11) as 
differencehoursbetween20151116and20151111 

```

## 转变（）

它将以不同的格式显示日期和时间。

### 句法

上述函数的语法 -

```
CONVERT(datatype, expression, style)

```

### 例子

以下查询将返回 MS SQL Server 中不同格式的日期和时间。

```
SELECT CONVERT(VARCHAR(19),GETDATE()) 
SELECT CONVERT(VARCHAR(10),GETDATE(),10) 
SELECT CONVERT(VARCHAR(10),GETDATE(),110)

```