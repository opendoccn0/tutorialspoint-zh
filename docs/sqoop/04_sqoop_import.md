# Sqoop - 导入

* * *

本章介绍如何将MySQL数据库的数据导入到Hadoop HDFS。“导入工具”将单个表从 RDBMS 导入到 HDFS。表中的每一行都被视为 HDFS 中的一条记录。所有记录都以文本数据形式存储在文本文件中，或者以二进制数据形式存储在 Avro 和序列文件中。

## 句法

以下语法用于将数据导入 HDFS。

```
$ sqoop import (generic-args) (import-args) 
$ sqoop-import (generic-args) (import-args)

```

### 例子

让我们以名为**emp**、**emp_add**和**emp_contact**的三个表为例，它们位于 MySQL 数据库服务器中名为 userdb 的数据库中。

这三个表及其数据如下。

### 雇员：

| ID | 姓名 | 度 | 薪水 | 部门 |
| 1201 | 戈帕尔 | 经理 | 50,000 | TP |
| 1202 | 马尼沙 | 校对读者 | 50,000 | TP |
| 1203 | 卡里尔 | PHP开发 | 30,000 | 交流电 |
| 1204 | 普拉桑特 | PHP开发 | 30,000 | 交流电 |
| 1204 | 克兰蒂 | 行政 | 20,000 | TP |

### 雇员添加：

| ID | 水 | 街道 | 城市 |
| 1201 | 288A | 维吉里 | 银禧 |
| 1202 | 108I | 奥克 | 秒坏 |
| 1203 | 144Z | 普古塔 | 氢 |
| 1204 | 78B | 古老的都市 | 秒坏 |
| 1205 | 720X | 海泰克 | 秒坏 |

### 员工联系方式：

| ID | PHNO | 电子邮件 |
| 1201 | 2356742 | gopal@tp.com |
| 1202 | 1661663 | manisha@tp.com |
| 1203 | 8887776 | khalil@ac.com |
| 1204 | 9988774 | prasanth@ac.com |
| 1205 | 1231231 | kranthi@tp.com |

## 导入表

Sqoop工具“import”用于将表数据以文本文件或二进制文件的形式导入到Hadoop文件系统中。

以下命令用于将**emp**表从 MySQL 数据库服务器导入到 HDFS。

```
$ sqoop import \
--connect jdbc:mysql://localhost/userdb \
--username root \
--table emp --m 1

```

如果执行成功，您将得到以下输出。

```
14/12/22 15:24:54 INFO sqoop.Sqoop: Running Sqoop version: 1.4.5
14/12/22 15:24:56 INFO manager.MySQLManager: Preparing to use a MySQL streaming resultset.
14/12/22 15:24:56 INFO tool.CodeGenTool: Beginning code generation
14/12/22 15:24:58 INFO manager.SqlManager: Executing SQL statement: 
   SELECT t.* FROM `emp` AS t LIMIT 1
14/12/22 15:24:58 INFO manager.SqlManager: Executing SQL statement: 
   SELECT t.* FROM `emp` AS t LIMIT 1
14/12/22 15:24:58 INFO orm.CompilationManager: HADOOP_MAPRED_HOME is /usr/local/hadoop
14/12/22 15:25:11 INFO orm.CompilationManager: Writing jar file: 
   /tmp/sqoop-hadoop/compile/cebe706d23ebb1fd99c1f063ad51ebd7/emp.jar
-----------------------------------------------------
-----------------------------------------------------
14/12/22 15:25:40 INFO mapreduce.Job: The url to track the job: 
   http://localhost:8088/proxy/application_1419242001831_0001/
14/12/22 15:26:45 INFO mapreduce.Job: Job job_1419242001831_0001 running in uber mode : 
   false
14/12/22 15:26:45 INFO mapreduce.Job: map 0% reduce 0%
14/12/22 15:28:08 INFO mapreduce.Job: map 100% reduce 0%
14/12/22 15:28:16 INFO mapreduce.Job: Job job_1419242001831_0001 completed successfully
-----------------------------------------------------
-----------------------------------------------------
14/12/22 15:28:17 INFO mapreduce.ImportJobBase: Transferred 145 bytes in 177.5849 seconds 
   (0.8165 bytes/sec)
14/12/22 15:28:17 INFO mapreduce.ImportJobBase: Retrieved 5 records.

```

要验证 HDFS 中导入的数据，请使用以下命令。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /emp/part-m-*

```

它显示了**emp**表的数据和字段，并用逗号 (,) 分隔。

```
1201, gopal,    manager, 50000, TP
1202, manisha,  preader, 50000, TP
1203, kalil,    php dev, 30000, AC
1204, prasanth, php dev, 30000, AC
1205, kranthi,  admin,   20000, TP

```

## 导入到目标目录

我们可以在使用Sqoop导入工具将表数据导入HDFS时指定目标目录。

以下是将目标目录指定为 Sqoop 导入命令选项的语法。

```
--target-dir <new or exist directory in HDFS>

```

以下命令用于将**emp_add**表数据导入到“/queryresult”目录中。

```
$ sqoop import \
--connect jdbc:mysql://localhost/userdb \
--username root \
--table emp_add \
--m 1 \
--target-dir /queryresult

```

以下命令用于验证 /queryresult 目录中从**emp_add**表导入的数据。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /queryresult/part-m-*

```

它将显示 emp_add 表数据，其中包含逗号 (,) 分隔的字段。

```
1201, 288A, vgiri,   jublee
1202, 108I, aoc,     sec-bad
1203, 144Z, pgutta,  hyd
1204, 78B,  oldcity, sec-bad
1205, 720C, hitech,  sec-bad

```

## 导入表数据的子集

我们可以使用 Sqoop 导入工具中的“where”子句导入表的子集。它在各自的数据库服务器中执行相应的SQL查询并将结果存储在HDFS中的目标目录中。

where 子句的语法如下。

```
--where <condition>

```

以下命令用于导入**emp_add**表数据的子集。子集查询用于检索居住在 Secunderabad 市的员工 ID 和地址。

```
$ sqoop import \
--connect jdbc:mysql://localhost/userdb \
--username root \
--table emp_add \
--m 1 \
--where “city =’sec-bad’” \
--target-dir /wherequery

```

以下命令用于验证 /wherequery 目录中从**emp_add**表导入的数据。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /wherequery/part-m-*

```

它将显示**emp_add**表数据，其中包含逗号 (,) 分隔的字段。

```
1202, 108I, aoc,     sec-bad
1204, 78B,  oldcity, sec-bad
1205, 720C, hitech,  sec-bad

```

## 增量导入

增量导入是一种仅导入表中新添加的行的技术。需要添加“incremental”、“check-column”和“last-value”选项来执行增量导入。

以下语法用于 Sqoop import 命令中的增量选项。

```
--incremental <mode>
--check-column <column name>
--last value <last check column value>

```

**让我们假设新添加到emp**表中的数据如下 -

```
1206, satish p, grp des, 20000, GR

```

以下命令用于在**emp**表中执行增量导入。

```
$ sqoop import \
--connect jdbc:mysql://localhost/userdb \
--username root \
--table emp \
--m 1 \
--incremental append \
--check-column id \
-last value 1205

```

以下命令用于验证从**emp**表导入到 HDFS emp/ 目录的数据。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /emp/part-m-*

```

它显示了**emp**表数据，并用逗号 (,) 分隔字段。

```
1201, gopal,    manager, 50000, TP
1202, manisha,  preader, 50000, TP
1203, kalil,    php dev, 30000, AC
1204, prasanth, php dev, 30000, AC
1205, kranthi,  admin,   20000, TP
1206, satish p, grp des, 20000, GR

```

以下命令用于查看**emp**表中修改或新添加的行。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /emp/part-m-*1

```

**它显示了emp**表中新添加的行，并用逗号 (,) 分隔字段。

```
1206, satish p, grp des, 20000, GR

```