# MariaDB - 序列

***

在10.0.3版本中，MariaDB引入了一个称为序列的存储引擎。它特别生成一个用于操作的整数序列，然后终止。该序列包含按降序或升序排列的正整数，并使用起始值、结束值和增量值。

由于其虚拟（不写入磁盘）性质，它不允许在多个查询中使用，只能在其原始查询中使用。但是，可以通过 `ALTER` 命令将序列表转换为标准表。如果删除转换后的表，顺序表仍然存在。序列也不能产生负数或以最小值/最大值旋转。

## 安装序列引擎

使用序列需要安装序列引擎，MariaDB 将其作为插件而不是二进制文件分发。使用以下命令安装它 -

```bash
INSTALL SONAME "ha_sequence";
```

安装后，验证它 -

```sql
SHOW ENGINES\G
```

请记住，安装引擎后，您无法创建具有使用序列语法名称的标准表，但可以创建具有序列语法名称的临时表。

## 创建序列

有两种创建序列的方法 -

*   创建一个表并使用 `AUTO_INCRMENT` 属性将列定义为自动增量。
*   使用现有数据库并使用序列 `SELECT` 查询来生成序列。该查询使用 `seq_[FROM]_to_[TO]` 或 `seq_[FROM]_to_[TO]_step_STEP` 语法。

最佳实践更喜欢使用第二种方法。查看下面给出的序列创建示例 -

```sql
SELECT * FROM seq_77_to_99;
```

序列有很多用途 -

*   找到列中的缺失值以防止操作中出现相关问题 -

```sql
SELECT myseq.seq FROM seq_22_to_28 myseq LEFT JOIN table1 t ON myseq.seq
   = x.y WHERE x.y IS NULL;
```

*   构建值的组合 -

```sql
SELECT x1.seq, x2.seq FROM seq_5_to_9 x1 JOIN seq_5_to_9 x2 ORDER BY 5, 6;
```

*   查找一个数字的倍数 -

```sql
SELECT seq FROM seq_3_to_100_step_4;
```

*   构建用于预订系统等应用程序的日期序列。
*   构造一个时间序列。