# HCatalog - 显示分区

* * *

分区是表格数据的一个条件，用于创建单独的表或视图。SHOW PARTITIONS 列出给定基表的所有现有分区。分区按字母顺序列出。在 Hive 0.6 之后，还可以指定分区规范的一部分来过滤结果列表。

您可以使用 SHOW PARTITIONS 命令查看特定表中存在的分区。本章介绍如何列出 HCatalog 中特定表的分区。

## 显示分区声明

语法如下 -

```
SHOW PARTITIONS table_name;

```

以下查询删除名为**employee**的表-

```
./hcat –e "Show partitions employee;"

```

成功执行查询后，您将看到以下响应 -

```
OK
Designation = IT
Time taken: 5.3 seconds

```

## 动态分区

HCatalog 将表组织成分区。它是一种根据日期、城市和部门等分区列的值将表划分为相关部分的方法。使用分区，可以很容易地查询一部分数据。

例如，名为**Tab1**的表包含员工数据，例如 id、name、dept 和 yoj（即加入年份）。假设您需要检索 2012 年加入的所有员工的详细信息。查询将在整个表中搜索所需的信息。但是，如果将员工数据按年份分区并将其存储在单独的文件中，则会减少查询处理时间。以下示例显示如何对文件及其数据进行分区 -

以下文件包含**员工数据**表。

### /tab1/员工数据/file1

```
id, name,   dept, yoj
1,  gopal,   TP, 2012
2,  kiran,   HR, 2012
3,  kaleel,  SC, 2013
4, Prasanth, SC, 2013

```

上述数据使用年份划分为两个文件。

### /tab1/employeedata/2012/file2

```
1, gopal, TP, 2012
2, kiran, HR, 2012

```

### /tab1/employeedata/2013/file3

```
3, kaleel,   SC, 2013
4, Prasanth, SC, 2013

```

## 添加分区

我们可以通过更改表来向表添加分区。假设我们有一个名为“ **employee”**的表，其中包含 ID、姓名、薪水、职称、部门和 yoj 等字段。

### 句法

```
ALTER TABLE table_name ADD [IF NOT EXISTS] PARTITION partition_spec
[LOCATION 'location1'] partition_spec [LOCATION 'location2'] ...;
partition_spec:
: (p_column = p_col_value, p_column = p_col_value, ...)

```

以下查询用于向**员工**表添加分区。

```
./hcat –e "ALTER TABLE employee ADD PARTITION (year = '2013') location '/2012/part2012';"

```

## 重命名分区

您可以使用 RENAME-TO 命令重命名分区。其语法如下 -

```
./hact –e "ALTER TABLE table_name PARTITION partition_spec RENAME TO PARTITION partition_spec;"

```

以下查询用于重命名分区 -

```
./hcat –e "ALTER TABLE employee PARTITION (year=’1203’) RENAME TO PARTITION (Yoj='1203');"

```

## 删除分区

用于删除分区的命令的语法如下 -

```
./hcat –e "ALTER TABLE table_name DROP [IF EXISTS] PARTITION partition_spec,.
   PARTITION partition_spec,...;"

```

以下查询用于删除分区 -

```
./hcat –e "ALTER TABLE employee DROP [IF EXISTS] PARTITION (year=’1203’);"

```