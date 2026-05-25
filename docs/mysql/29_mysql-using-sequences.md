# 使用 MySQL 序列

* * *

序列是根据特定需求按顺序生成的一组整数 1、2、3...。序列在数据库中经常使用，因为许多应用程序要求表中的每一行都包含唯一的值，而序列提供了一种简单的生成方法。

本章介绍如何在 MySQL 中使用序列。

## 使用 AUTO_INCREMENT 列

在 MySQL 中使用序列的最简单方法是将列定义为**AUTO_INCRMENT**，并将其余的事情留给 MySQL 来处理。

### 例子

尝试以下示例。这将创建表，然后它将在该表中插入几行，其中不需要提供记录 ID，因为它是由 MySQL 自动递增的。

```
mysql> CREATE TABLE insect
   -> (
   -> id INT UNSIGNED NOT NULL AUTO_INCREMENT,
   -> PRIMARY KEY (id),
   -> name VARCHAR(30) NOT NULL, # type of insect
   -> date DATE NOT NULL, # date collected
   -> origin VARCHAR(30) NOT NULL # where collected
);
Query OK, 0 rows affected (0.02 sec)
mysql> INSERT INTO insect (id,name,date,origin) VALUES
   -> (NULL,'housefly','2001-09-10','kitchen'),
   -> (NULL,'millipede','2001-09-10','driveway'),
   -> (NULL,'grasshopper','2001-09-10','front yard');
Query OK, 3 rows affected (0.02 sec)
Records: 3  Duplicates: 0  Warnings: 0
mysql> SELECT * FROM insect ORDER BY id;
+----+-------------+------------+------------+
| id |    name     |    date    |   origin   |
+----+-------------+------------+------------+
|  1 |  housefly   | 2001-09-10 |   kitchen  |
|  2 |  millipede  | 2001-09-10 |  driveway  |
|  3 | grasshopper | 2001-09-10 | front yard |
+----+-------------+------------+------------+
3 rows in set (0.00 sec)

```

## 获取 AUTO_INCREMENT 值

LAST_INSERT_ID **( )**是一个 SQL 函数，因此您可以在任何了解如何发出 SQL 语句的客户端中使用它。另外，PERL 和 PHP 脚本提供了专有函数来检索最后一条记录的自动递增值。

### PERL 示例

使用**mysql_insertid**属性获取查询生成的**AUTO_INCRMENT值。**该属性可通过数据库句柄或语句句柄访问，具体取决于发出查询的方式。

以下示例通过数据库句柄引用它。

```
$dbh->do ("INSERT INTO insect (name,date,origin)
VALUES('moth','2001-09-14','windowsill')");
my $seq = $dbh->{mysql_insertid};

```

### PHP 示例

发出生成 AUTO_INCRMENT 值的查询后，通过调用**mysql_insert_id( )**命令检索该值。

```
mysql_query ("INSERT INTO insect (name,date,origin)
VALUES('moth','2001-09-14','windowsill')", $conn_id);
$seq = mysql_insert_id ($conn_id);

```

## 对现有序列重新编号

可能存在这样的情况：您从表中删除了许多记录，并且想要对所有记录重新排序。这可以通过使用一个简单的技巧来完成，但是如果您的表与另一个表有连接，那么您应该非常小心地这样做。

如果您确定 AUTO_INCRMENT 列的重新排序是不可避免的，则执行此操作的方法是从表中删除该列，然后再次添加它。

以下示例演示如何使用此技术对表中的**id 值重新编号。**

```
mysql> ALTER TABLE insect DROP id;
mysql> ALTER TABLE insect
   -> ADD id INT UNSIGNED NOT NULL AUTO_INCREMENT FIRST,
   -> ADD PRIMARY KEY (id);

```

### 以特定值开始序列

默认情况下，MySQL 将从 1 开始序列，但您也可以在创建表时指定任何其他数字。

下面的程序是一个例子，展示了MySQL如何从100开始序列。

```
mysql> CREATE TABLE insect
   -> (
   -> id INT UNSIGNED NOT NULL AUTO_INCREMENT = 100,
   -> PRIMARY KEY (id),
   -> name VARCHAR(30) NOT NULL, # type of insect
   -> date DATE NOT NULL, # date collected
   -> origin VARCHAR(30) NOT NULL # where collected
);

```

或者，您可以创建表，然后使用**ALTER TABLE**命令设置初始序列值。

```
mysql> ALTER TABLE t AUTO_INCREMENT = 100;

```