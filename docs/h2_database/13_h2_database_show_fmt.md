# H2 数据库 - 显示

* * *

`SHOW` 是用于显示表的模式、表或列的列表的命令。

## 句法

以下是 `SHOW` 命令的通用语法。

```
SHOW { SCHEMAS | TABLES [ FROM schemaName ] | 
COLUMNS FROM tableName [ FROM schemaName ] }
```

## 例子

以下命令可用于获取当前数据库中的表列表。

```
SHOW TABLES;
```

上述命令产生以下输出。

| 表名 | TABLE_SCHEMA |
| 顾客 | 民众 |
| 电磁脉冲 | 民众 |