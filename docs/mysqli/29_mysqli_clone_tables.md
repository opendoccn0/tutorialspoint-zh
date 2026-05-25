# MySQLi - 克隆表

* * *

可能存在这样的情况：您需要表的精确副本，但 CREATE TABLE ... SELECT 不适合您的目的，因为该副本必须包含相同的索引、默认值等。

您可以通过以下步骤处理这种情况 -

*   使用 SHOW CREATE TABLE 获取指定源表的结构、索引等的 CREATE TABLE 语句。

*   修改语句，将表名修改为克隆表的表名，并执行该语句。这样，您将拥有精确的克隆表。

*   或者，如果您还需要复制表内容，也可以发出 INSERT INTO ... SELECT 语句。

## 例子

尝试以下示例来为**tutorials_inf**创建克隆表。

## 步骤1

获取有关表的完整结构。

```
mysql> SHOW CREATE TABLE tutorials_inf \G;
*************************** 1\. row ***************************
       Table: tutorials_inf
Create Table: CREATE TABLE `tutorials_inf` (
   `id` int(11) NOT NULL,
   `name` varchar(20) NOT NULL,
   PRIMARY KEY (`id`),
   UNIQUE KEY `AUTHOR_INDEX` (`name`),
   UNIQUE KEY `NAME_INDEX` (`name`),
   KEY `id` (`id`)
) ENGINE = InnoDB DEFAULT CHARSET = latin1
1 row in set (0.05 sec)

ERROR: No query specified

```

## 第2步

重命名该表并创建另一个表。

```
mysql> CREATE TABLE tutorials_clone(
   → id int(11) NOT NULL,
   → name varchar(20) NOT NULL,
   → PRIMARY KEY (id),
   → UNIQUE KEY AUTHOR_INDEX (name),
   → UNIQUE KEY NAME_INDEX (name),
   →  KEY id (id));
Query OK, 0 rows affected (1.80 sec)

```

## 步骤3

执行步骤 2 后，您将在数据库中创建一个克隆表。如果您想从旧表复制数据，则可以使用 INSERT INTO...SELECT 语句来完成。

```
mysql> INSERT INTO tutorials_clone(id,name) SELECT id,name from tutorials_inf;
Query OK, 4 rows affected (0.19 sec)
Records: 4  Duplicates: 0  Warnings: 0

```

最后，您将拥有您想要的精确克隆表。