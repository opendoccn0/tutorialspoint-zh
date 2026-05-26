# PostgreSQL - 自动增量

PostgreSQL 的数据类型有`smallserial`、`serial`和`bigserial`；这些不是真正的类型，而仅仅是创建唯一标识符列的符号方便。这些类似于其他一些数据库支持的 `AUTO_INCRMENT` 属性。

如果您希望`serial`列具有唯一约束或成为主键，则现在必须指定它，就像任何其他数据类型一样。

类型名称`serial`创建一个`integer`列。类型名称`bigserial`创建一个`bigint`列。如果您预计在表的生命周期内使用超过 2^(31) 个标识符，则应使用`bigserial`。类型名称`smallserial`创建一个`smallint`列。

## 句法

`SERIAL`数据类型的基本用法如下 -

```sql
CREATE TABLE tablename (
   colname SERIAL
);
```

## 例子

考虑要创建的 `COMPANY` 表如下 -

```sql
testdb=# CREATE TABLE COMPANY(
   ID  SERIAL PRIMARY KEY,
   NAME           TEXT      NOT NULL,
   AGE            INT       NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
);
```

现在，将以下记录插入表 `COMPANY` -

```sql
INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ( 'Paul', 32, 'California', 20000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ('Allen', 25, 'Texas', 15000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ('Teddy', 23, 'Norway', 20000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ( 'Mark', 25, 'Rich-Mond ', 65000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ( 'David', 27, 'Texas', 85000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ( 'Kim', 22, 'South-Hall', 45000.00 );

INSERT INTO COMPANY (NAME,AGE,ADDRESS,SALARY)
VALUES ( 'James', 24, 'Houston', 10000.00 );
```

这将向表 `COMPANY` 中插入七个元组，并且 `COMPANY` 将具有以下记录 -

```sql
 id | name  | age | address    | salary
----+-------+-----+------------+--------
  1 | Paul  |  32 | California |  20000
  2 | Allen |  25 | Texas      |  15000
  3 | Teddy |  23 | Norway     |  20000
  4 | Mark  |  25 | Rich-Mond  |  65000
  5 | David |  27 | Texas      |  85000
  6 | Kim   |  22 | South-Hall |  45000
  7 | James |  24 | Houston    |  10000
```