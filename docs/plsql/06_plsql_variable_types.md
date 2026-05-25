# PL/SQL - 变量

* * *

在本章中，我们将讨论 Pl/SQL 中的变量。变量只不过是我们的程序可以操作的存储区域的名称。PL/SQL中的每个变量都有一个特定的数据类型，它决定了变量内存的大小和布局；可以存储在该内存中的值的范围以及可以应用于变量的操作集。

PL/SQL 变量的名称由一个字母组成（可选地后跟更多字母、数字、美元符号、下划线和数字符号），并且不应超过 30 个字符。默认情况下，变量名称不区分大小写。不能使用保留的 PL/SQL 关键字作为变量名。

PL/SQL 编程语言允许定义各种类型的变量，例如日期时间数据类型、记录、集合等，我们将在后续章节中介绍。在本章中，我们只研究基本变量类型。

## PL/SQL 中的变量声明

PL/SQL 变量必须在声明部分或包中声明为全局变量。当声明变量时，PL/SQL 会为变量的值分配内存，并且存储位置由变量名称标识。

声明变量的语法是 -

```
variable_name [CONSTANT] datatype [NOT NULL] [:= | DEFAULT initial_value] 

```

其中，*variable_name*是 PL/SQL 中的有效标识符，*datatype*必须是有效的 PL/SQL 数据类型或我们在上一章中已经讨论过的任何用户定义的数据类型。一些有效的变量声明及其定义如下所示 -

```
sales number(10, 2); 
pi CONSTANT double precision := 3.1415; 
name varchar2(25); 
address varchar2(100);

```

当您提供数据类型的大小、小数位数或精度限制时，称为**约束声明**。受约束的声明比不受约束的声明需要更少的内存。例如 -

```
sales number(10, 2); 
name varchar2(25); 
address varchar2(100); 

```

## 在 PL/SQL 中初始化变量

每当声明变量时，PL/SQL 都会为其分配默认值 NULL。如果要使用 NULL 值以外的值初始化变量，可以在声明期间使用以下任一方法执行此操作 -

*   DEFAULT关键字**_**

*   赋值**运算**符

例如 -

```
counter binary_integer := 0; 
greetings varchar2(20) DEFAULT 'Have a Good Day';

```

您还可以使用**NOT NULL**约束指定变量不应具有**NULL**值。如果使用 NOT NULL 约束，则必须显式为该变量分配初始值。

 **正确初始化变量是一个很好的编程习惯，否则有时程序会产生意外的结果。尝试以下使用各种类型变量的示例 -

```
DECLARE 
   a integer := 10; 
   b integer := 20; 
   c integer; 
   f real; 
BEGIN 
   c := a + b; 
   dbms_output.put_line('Value of c: ' || c); 
   f := 70.0/3.0; 
   dbms_output.put_line('Value of f: ' || f); 
END; 
/  

```

执行上述代码时，会产生以下结果 -

```
Value of c: 30 
Value of f: 23.333333333333333333  

PL/SQL procedure successfully completed. 

```

## PL/SQL 中的变量作用域

PL/SQL允许块的嵌套，即每个程序块可以包含另一个内部块。如果变量是在内部块中声明的，则外部块无法访问该变量。但是，如果声明了一个变量并且外部块可以访问该变量，那么所有嵌套的内部块也可以访问该变量。有两种类型的变量范围 -

*   **局部变量**- 在内部块中声明的变量，外部块无法访问。

*   **全局变量**- 在最外层块或包中声明的变量。

以下示例以简单形式显示了**局部**变量和**全局**变量的用法-

```
DECLARE 
   -- Global variables  
   num1 number := 95;  
   num2 number := 85;  
BEGIN  
   dbms_output.put_line('Outer Variable num1: ' || num1); 
   dbms_output.put_line('Outer Variable num2: ' || num2); 
   DECLARE  
      -- Local variables 
      num1 number := 195;  
      num2 number := 185;  
   BEGIN  
      dbms_output.put_line('Inner Variable num1: ' || num1); 
      dbms_output.put_line('Inner Variable num2: ' || num2); 
   END;  
END; 
/ 

```

执行上述代码时，会产生以下结果 -

```
Outer Variable num1: 95 
Outer Variable num2: 85 
Inner Variable num1: 195 
Inner Variable num2: 185  

PL/SQL procedure successfully completed. 

```

## 将 SQL 查询结果分配给 PL/SQL 变量

您可以使用SQL 的**SELECT INTO**语句为 PL/SQL 变量赋值。**对于SELECT 列表**中的每一项， **INTO 列表**中必须有一个相应的、类型兼容的变量。下面的例子说明了这个概念。让我们创建一个名为 CUSTOMERS 的表 -

（**SQL语句请参考[SQL教程](/sql/index.htm)**）

```
CREATE TABLE CUSTOMERS( 
   ID   INT NOT NULL, 
   NAME VARCHAR (20) NOT NULL, 
   AGE INT NOT NULL, 
   ADDRESS CHAR (25), 
   SALARY   DECIMAL (18, 2),        
   PRIMARY KEY (ID) 
);  

Table Created  

```

现在让我们在表中插入一些值 -

```
INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (1, 'Ramesh', 32, 'Ahmedabad', 2000.00 );  

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (2, 'Khilan', 25, 'Delhi', 1500.00 );  

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (3, 'kaushik', 23, 'Kota', 2000.00 );

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (4, 'Chaitali', 25, 'Mumbai', 6500.00 ); 

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (5, 'Hardik', 27, 'Bhopal', 8500.00 );  

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (6, 'Komal', 22, 'MP', 4500.00 ); 

```

以下程序使用SQL 的**SELECT INTO 子句将上表中的值分配给 PL/SQL 变量 -**

```
DECLARE 
   c_id customers.id%type := 1; 
   c_name  customers.name%type; 
   c_addr customers.address%type; 
   c_sal  customers.salary%type; 
BEGIN 
   SELECT name, address, salary INTO c_name, c_addr, c_sal 
   FROM customers 
   WHERE id = c_id;  
   dbms_output.put_line 
   ('Customer ' ||c_name || ' from ' || c_addr || ' earns ' || c_sal); 
END; 
/  

```

执行上述代码时，会产生以下结果 -

```
Customer Ramesh from Ahmedabad earns 2000  

PL/SQL procedure completed successfully

```**