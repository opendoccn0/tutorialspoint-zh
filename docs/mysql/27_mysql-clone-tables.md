# MySQL - 克隆表

* * *

可能存在这样的情况：您需要表的精确副本，但**CREATE TABLE ... SELECT**不适合您的目的，因为该副本必须包含相同的索引、默认值等。

您可以按照以下步骤处理这种情况 -

*   使用 SHOW CREATE TABLE 获取指定源表的结构、索引等的 CREATE TABLE 语句。

*   修改语句，将表名修改为克隆表的表名，并执行该语句。这样，您将拥有精确的克隆表。

*   或者，如果您还需要复制表内容，也可以发出 INSERT INTO ... SELECT 语句。

### 例子

尝试以下示例来为**tutorials_tbl**创建克隆表。

**步骤 1** - 获取有关表的完整结构。

```
mysql> SHOW CREATE TABLE tutorials_tbl \G;
*************************** 1\. row ***************************
      Table: tutorials_tbl
Create Table: CREATE TABLE `tutorials_tbl` (
   `tutorial_id` int(11) NOT NULL auto_increment,
   `tutorial_title` varchar(100) NOT NULL default '',
   `tutorial_author` varchar(40) NOT NULL default '',
   `submission_date` date default NULL,
   PRIMARY KEY  (`tutorial_id`),
   UNIQUE KEY `AUTHOR_INDEX` (`tutorial_author`)
) TYPE = MyISAM
1 row in set (0.00 sec)

ERROR:
No query specified

```

**步骤 2** - 重命名该表并创建另一个表。

```
mysql> CREATE TABLE clone_tbl (
   -> tutorial_id int(11) NOT NULL auto_increment,
   -> tutorial_title varchar(100) NOT NULL default '',
   -> tutorial_author varchar(40) NOT NULL default '',
   -> submission_date date default NULL,
   -> PRIMARY KEY  (tutorial_id),
   -> UNIQUE KEY AUTHOR_INDEX (tutorial_author)
-> ) TYPE = MyISAM;
Query OK, 0 rows affected (1.80 sec)

```

**步骤 3** - 执行步骤 2 后，您将在数据库中创建一个克隆表。如果您想从旧表复制数据，则可以使用 INSERT INTO...SELECT 语句来完成。

```
mysql> INSERT INTO clone_tbl (tutorial_id,
   -> tutorial_title,
   -> tutorial_author,
   -> submission_date)

   -> SELECT tutorial_id,tutorial_title,
   -> tutorial_author,submission_date
   -> FROM tutorials_tbl;
Query OK, 3 rows affected (0.07 sec)
Records: 3  Duplicates: 0  Warnings: 0

```

最后，您将拥有一个与您想要的完全相同的克隆表。