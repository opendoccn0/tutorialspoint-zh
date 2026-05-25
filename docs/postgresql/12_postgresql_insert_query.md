# PostgreSQL - 插入查询

* * *

PostgreSQL **INSERT INTO**语句允许将新行插入表中。可以一次插入一行，也可以插入多行作为查询结果。

## 句法

INSERT INTO 语句的基本语法如下 -

```
INSERT INTO TABLE_NAME (column1, column2, column3,...columnN)
VALUES (value1, value2, value3,...valueN);

```

*   这里，column1、column2、...columnN 是表中要插入数据的列的名称。

*   目标列名称可以按任何顺序列出。VALUES 子句或查询提供的值与从左到右的显式或隐式列列表相关联。

如果要为表的所有列添加值，则可能不需要在 SQL 查询中指定列名称。但是，请确保值的顺序与表中列的顺序相同。SQL INSERT INTO 语法如下 -

```
INSERT INTO TABLE_NAME VALUES (value1,value2,value3,...valueN);

```

## 输出

下表总结了输出消息及其含义 -

| S. 编号 | 输出消息和描述 |
| 1 | **插入 oid 1**如果仅插入一行，则返回消息。oid 是插入行的数字 OID。 |
| 2 | **插入 0 #**如果插入多行则返回消息。# 是插入的行数。 |

## 例子

让我们在**testdb**中创建 COMPANY 表，如下所示 -

```
CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL,
   JOIN_DATE	  DATE
);

```

以下示例将一行插入 COMPANY 表 -

```
INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY,JOIN_DATE) VALUES (1, 'Paul', 32, 'California', 20000.00,'2001-07-13');

```

下面的例子是插入一行；这里省略了*薪水*列，因此它将具有默认值 -

```
INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,JOIN_DATE) VALUES (2, 'Allen', 25, 'Texas', '2007-12-13');

```

以下示例对 JOIN_DATE 列使用 DEFAULT 子句，而不是指定值 -

```
INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY,JOIN_DATE) VALUES (3, 'Teddy', 23, 'Norway', 20000.00, DEFAULT );

```

以下示例使用多行 VALUES 语法插入多行 -

```
INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY,JOIN_DATE) VALUES (4, 'Mark', 25, 'Rich-Mond ', 65000.00, '2007-12-13' ), (5, 'David', 27, 'Texas', 85000.00, '2007-12-13');

```

所有上述语句都会在 COMPANY 表中创建以下记录。下一章将教您如何显示表中的所有这些记录。

```
ID        NAME        AGE        ADDRESS     SALARY	  JOIN_DATE
----      ----------  -----      ----------  -------      --------
1         Paul        32         California  20000.0      2001-07-13
2         Allen       25         Texas                    2007-12-13
3         Teddy       23         Norway      20000.0
4         Mark        25         Rich-Mond   65000.0      2007-12-13
5         David       27         Texas       85000.0      2007-12-13

```