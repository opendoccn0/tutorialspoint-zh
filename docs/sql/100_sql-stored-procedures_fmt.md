# SQL-存储过程

## SQL 存储过程

SQL**存储过程**是一组预编译的 SQL 语句（准备好的 SQL 代码），只需在需要时调用它即可重用。

它可用于执行各种数据库操作，例如插入、更新或删除数据、生成报告以及执行复杂的计算。存储过程非常有用，因为它们允许您将一组 SQL 语句封装（捆绑）为一个单元，并使用不同的参数重复执行它们，从而易于管理和重用代码。

> 过程与函数具有类似的结构：它们接受参数并在我们调用它们时执行操作。但是，它们之间的区别在于 SQL 存储过程更容易编写或创建，而函数具有更严格的结构并支持更少的子句。

### 句法

创建 SQL 存储过程的基本语法如下：

```sql
DELIMITER //
CREATE PROCEDURE procedure_name(parameter1 datatype, parameter2 datatype, ...)
BEGIN
   -- SQL statements to be executed
END
DELIMITER ;
```

*   `CREATE PROCEDURE` 语句用于创建过程。我们可以根据需要定义任意数量的输入参数。

*   组成该过程的 SQL 语句放置在 `BEGIN` 和 `END` 关键字之间。

## 创建程序

我们可以使用 SQL 中的 `CREATE PROCEDURE` 语句创建存储过程。以下是创建存储过程的简单步骤：

1.  为该过程选择一个名称。
2.  编写该过程的 SQL 代码。
3.  然后我们可以通过使用不同的输入参数执行存储过程来测试它。

### 例子

为了更好地理解它，让我们考虑一下 `CUSTOMERS` 表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资等，如下所示：

```sql
CREATE TABLE CUSTOMERS (
   ID INT NOT NULL,
   NAME VARCHAR (20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
   PRIMARY KEY (ID)
);
```

现在，使用 `INSERT` 语句将值插入到该表中，如下所示：

```sql
INSERT INTO CUSTOMERS VALUES
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(2, 'Khilan', 25, 'Delhi', 1500.00),
(3, 'Kaushik', 23, 'Kota', 2000.00),
(4, 'Chaitali', 25, 'Mumbai', 6500.00),
(5, 'Hardik', 27, 'Bhopal', 8500.00),
(6, 'Komal', 22, 'Hyderabad', 4500.00),
(7, 'Muffy', 24, 'Indore', 10000.00);
```

该表将创建为：

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，让我们看一个创建存储过程的简单示例，该存储过程接受输入参数并返回结果集。

在以下查询中，我们将创建名为 `GetCustomerInfo` 的存储过程。然后我们为它提供一个名为 `@CustomerAge` 的输入参数。然后，存储过程从 `CUSTOMERS` 表中选择 `AGE` 值与输入参数匹配的所有记录。

```sql
DELIMITER //
CREATE PROCEDURE GetCustomerInfo(IN CustomerAge INT)
   BEGIN
      SELECT * FROM CUSTOMERS WHERE AGE = CustomerAge;
   END //
DELIMITER ;
```

### 输出

这将产生以下结果：

```
Query OK, 0 rows affected (0.01 sec)
```

### 确认

我们可以通过使用 `CALL` 语句执行存储过程来测试它，如下所示：

```sql
CALL GetCustomerInfo(25);
```

这将返回 `CUSTOMERS` 表中客户年龄为 25 岁的所有列。

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |

## 存储过程参数类型

数据库系统中的存储过程可以具有不同类型的参数，这些参数是执行存储过程时将传递给存储过程的值的占位符。以下是 SQL 中不同类型的存储过程参数：

| 编号 | 参数及说明 |
| --- | --- |
| 1 | **输入参数** - 这些参数用于将值从调用语句传递到存储过程。 |
| 2 | **输出参数** - 这些参数用于从存储过程返回值。 |
| 3 | **输入/输出参数** - 这些参数允许存储过程接受输入值并返回输出值。 |

## 带 IN 参数的过程

`IN` 是将接收输入值的过程的默认参数。当调用存储过程时，我们可以将值作为参数传递。

这些值是只读的，因此不能由存储过程修改。

### 例子

在下面的查询中，我们创建一个存储过程，它将客户 ID 作为输入参数并返回相应的客户工资。

过程主体仅执行 `SELECT` 语句以从 `CUSTOMERS` 表中检索 `SALARY` 列，其中 `ID` 与输入参数匹配。

```sql
DELIMITER //
CREATE PROCEDURE GetCustomerSalary(IN CustomerID Int)
   BEGIN
      SELECT SALARY FROM CUSTOMERS WHERE ID = CustomerID;
   END //
DELIMITER ;
```

### 输出

这将产生以下结果：

```
Query OK, 0 rows affected (0.01 sec)
```

### 确认

我们可以通过使用不同的 ID 作为输入参数来执行它来测试它，如下面的查询所示：

```sql
CALL GetCustomerSalary(6);
```

这将返回 ID 为 6 的客户的工资，假设 `CUSTOMERS` 表中有相应的行：

| 薪水 |
| --- |
| 4500.00 |

## 带有 OUT 参数的过程

`OUT` 参数用于返回过程的输出值。

请注意，使用 `OUT` 参数时，在将其传递给存储过程时，我们必须在参数名称之前指定关键字 `OUT`。这告诉 SQL 数据库该参数是输出参数，应该在存储过程中分配一个值。

### 例子

在下面的查询中，我们创建一个存储过程，用于计算具有相同年龄的客户的记录数，并将该计数分配给保存记录数的 `total` 变量。

过程主体执行 `SELECT` 语句以从 `CUSTOMERS` 表中获取具有相同年龄的记录数。

```sql
DELIMITER //
CREATE PROCEDURE GetDetail(OUT total INT)
   BEGIN
      SELECT COUNT(AGE) INTO total FROM CUSTOMERS
      WHERE AGE = 25;
   END //
DELIMITER ;
```

调用创建的过程并传递 `total` 参数。

```sql
CALL GetDetail(@total);
```

在这里，我们使用 `SELECT` 语句并获取计数：

```sql
SELECT @total;
```

### 输出

这将产生以下结果：

| @total |
| --- |
| 2 |

### 确认

为了验证该过程是否已创建，我们可以使用以下查询：

```sql
SHOW CREATE PROCEDURE GetDetail;
```

## 带有 INOUT 参数的过程

`INOUT` 参数是 `IN` 参数和 `OUT` 参数的组合。您可以使用相同的参数将数据传递到存储过程并从存储过程接收数据。

要在存储过程中声明 `INOUT` 参数，我们需要在参数名称之前指定`INOUT`关键字。

### 例子

在以下查询中，我们向存储过程提供两个 `INOUT` 参数：`cust_id`和`curr_Salary`。这两个参数同时用作输入和输出参数。

该存储过程首先使用 `cust_id` 参数从数据库中检索客户的当前工资。然后，它将工资增加 10%，并使用相同的参数更新数据库中的客户工资。

```sql
DELIMITER //
CREATE PROCEDURE increaseSalary(INOUT Cust_Id Int, INOUT curr_Salary Int)
   BEGIN
      SELECT SALARY INTO curr_Salary FROM CUSTOMERS WHERE ID = Cust_Id;
      SET curr_Salary = curr_Salary * 1.1;
      UPDATE CUSTOMERS SET SALARY = curr_Salary WHERE ID = Cust_Id;
   END //
DELIMITER ;
```

### 输出

这将产生以下结果：

```
Query OK, 0 rows affected (0.01 sec)
```

### 确认

我们可以通过使用不同的 ID 或输入参数执行它来测试它，如下面的查询所示：

```sql
SET @customerID = 1;
SET @salary = 0.0;
CALL increaseSalary(@customerID, @salary);
```

以下是从存储过程中选择更新的工资的查询：

```sql
SELECT @salary AS updated_salary;
```

结果集的获得如下：

| updated_salary |
| --- |
| 2200 |

## 存储过程的优点

以下是存储过程的优点：

*   **改进的性能：** 存储过程预先编译并存储在服务器上，因此它们的执行速度比从客户端应用程序发送的 SQL 语句更快。
*   **代码重用：** 存储过程可以从不同的客户端应用程序调用，这意味着相同的代码可以在不同的应用程序之间重用。这减少了开发时间和维护成本。
*   **减少网络流量：** 由于存储过程是在服务器上执行，因此只将结果返回给客户端，从而减少了网络流量，提高了应用程序性能。
*   **更好的安全性：** 存储过程可用于强制执行安全规则并防止对敏感数据进行未经授权的访问。它们还可以限制用户可以执行的操作，从而更容易维护数据完整性和一致性。
*   **简化维护：** 通过将 SQL 代码存储在单个位置，可以更轻松地维护和更新代码。这使得修复错误、添加新功能和优化性能变得更加容易。

## 存储过程的缺点

以下是存储过程的缺点：

*   **增加的开销：** 存储过程比简单的 SQL 语句消耗更多的服务器资源，特别是在频繁使用或执行复杂操作时。
*   **可移植性有限：** 存储过程通常特定于特定的数据库管理系统 (DBMS)，这意味着它们可能不容易移植到其他 DBMS。
*   **调试挑战：** 调试存储过程比调试简单的 SQL 语句更具挑战性，特别是当涉及多层代码时。
*   **安全风险：** 如果存储过程编写不正确，则可能会带来安全风险，特别是当它们用于访问敏感数据或执行可能损害数据库完整性的操作时。