# PL/SQL - 事务

* * *

在本章中，我们将讨论 PL/SQL 中的事务。数据库**事务**是一个Atomics工作单元，可能由一个或多个相关的 SQL 语句组成。之所以称为Atomics，是因为构成事务的SQL 语句带来的数据库修改可以共同提交，即永久保存到数据库中，也可以从数据库回滚（撤消）。

成功执行的 SQL 语句和提交的事务并不相同。即使 SQL 语句执行成功，除非包含该语句的事务已提交，否则它可以回滚，并且可以撤消该语句所做的所有更改。

## 开始和结束交易

一笔交易有**开始**和**结束**。当发生以下事件之一时，交易开始 -

*   第一条 SQL 语句在连接到数据库后执行。

*   事务完成后发出的每个新 SQL 语句。

当发生以下事件之一时，交易结束 -

*   发出COMMIT或**ROLLBACK语句****。**

***   发出**DDL**语句，例如**CREATE TABLE语句；**因为在这种情况下会自动执行 COMMIT。

    *   发出**DCL**语句，例如**GRANT语句；**因为在这种情况下会自动执行 COMMIT。

    *   用户与数据库断开连接。

    *   用户通过发出**EXIT**命令退出**SQL*PLUS**，自动执行 COMMIT。

    ***   SQL*Plus 异常终止，自动执行**ROLLBACK 。**

    *   **DML**语句失败；在这种情况下，会自动执行 ROLLBACK 来撤消该 DML 语句。**** 

 ****## 进行交易

通过发出 SQL 命令 COMMIT 使事务永久化。COMMIT 命令的一般语法是 -

```
COMMIT;

```

例如，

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

COMMIT;

```

## 回滚事务

可以使用 ROLLBACK 命令撤消在未 COMMIT 的情况下对数据库所做的更改。

ROLLBACK 命令的一般语法是 -

```
ROLLBACK [TO SAVEPOINT < savepoint_name>]; 

```

当事务由于某些前所未有的情况（例如系统故障）而中止时，自提交以来的整个事务都会自动回滚。如果您不使用**savepoint**，则只需使用以下语句即可回滚所有更改 -

```
ROLLBACK;

```

### 保存点

保存点是一种标记，有助于通过设置一些检查点将长事务分割成更小的单元。通过在长事务中设置保存点，您可以根据需要回滚到检查点。这是通过发出**SAVEPOINT**命令来完成的。

SAVEPOINT 命令的一般语法是 -

```
SAVEPOINT < savepoint_name >;

```

例如

```
INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (7, 'Rajnish', 27, 'HP', 9500.00 ); 

INSERT INTO CUSTOMERS (ID,NAME,AGE,ADDRESS,SALARY) 
VALUES (8, 'Riddhi', 21, 'WB', 4500.00 ); 
SAVEPOINT sav1;

UPDATE CUSTOMERS 
SET SALARY = SALARY + 1000; 
ROLLBACK TO sav1;

UPDATE CUSTOMERS 
SET SALARY = SALARY + 1000 
WHERE ID = 7; 
UPDATE CUSTOMERS 
SET SALARY = SALARY + 1000 
WHERE ID = 8; 

COMMIT;

```

**ROLLBACK TO sav1** - 此语句将所有更改回滚到您标记保存点 sav1 的位置。

之后，您所做的新更改将开始。

## 自动交易控制

要在执行**INSERT、UPDATE**或**DELETE**命令时自动执行**COMMIT ，您可以将****AUTOCOMMIT**环境变量设置为 -

 ******```
SET AUTOCOMMIT ON; 

```

您可以使用以下命令关闭自动提交模式 -

```
SET AUTOCOMMIT OFF;

```**********