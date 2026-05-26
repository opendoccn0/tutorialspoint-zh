# HCatalog - 更改表

本章介绍如何更改表的属性，例如更改表名称、更改列名称、添加列以及删除或替换列。

## 修改表语句

您可以使用 `ALTER TABLE` 语句更改 Hive 中的表。

### 句法

该语句根据我们希望在表中修改的属性采用以下任何语法。

```
ALTER TABLE name RENAME TO new_name
ALTER TABLE name ADD COLUMNS (col_spec[, col_spec ...])
ALTER TABLE name DROP [COLUMN] column_name
ALTER TABLE name CHANGE column_name new_name new_type
ALTER TABLE name REPLACE COLUMNS (col_spec[, col_spec ...])
```

下面解释了一些场景。

## 重命名为...声明

以下查询将表从 `employee` 重命名为 `emp`。

```
./hcat –e "ALTER TABLE employee RENAME TO emp;"
```

## 变更声明

下表包含 `employee` 表的字段，并显示了要更改的字段（以粗体显示）。

| 字段名称 | 从数据类型转换 | 更改字段名称 | 转换为数据类型 |
| --- | --- | --- | --- |
| 开斋节 | 整数 | 开斋节 | 整数 |
| 姓名 | 细绳 | 埃纳姆 | 细绳 |
| 薪水 | 漂浮 | 薪水 | 双倍的 |
| 指定 | 细绳 | 指定 | 细绳 |

以下查询使用上述数据重命名列名称和列数据类型 -

```
./hcat –e "ALTER TABLE employee CHANGE name ename String;"
./hcat –e "ALTER TABLE employee CHANGE salary salary Double;"
```

## 添加列语句

以下查询将名为 `dept` 的列添加到 `employee` 表中。

```
./hcat –e "ALTER TABLE employee ADD COLUMNS (dept STRING COMMENT 'Department name');"
```

## 替换语句

以下查询从 `employee` 表中删除所有列，并将其替换为 `eid` 和 `ename` 列 -

```
./hcat – e "ALTER TABLE employee REPLACE COLUMNS ( eid INT empid Int, ename STRING name String);"
```

## 删除表语句

本章介绍如何删除 HCatalog 中的表。当您从元存储中删除表时，它会删除表/列数据及其元数据。可以是普通表（存储在metastore中）或外部表（存储在本地文件系统中）；HCatalog 以相同的方式处理两者，无论其类型如何。

语法如下 -

```
DROP TABLE [IF EXISTS] table_name;
```

以下查询删除名为 `employee` 的表-

```
./hcat –e "DROP TABLE IF EXISTS employee;"
```

成功执行查询后，您将看到以下响应 -

```
OK
Time taken: 5.3 seconds
```