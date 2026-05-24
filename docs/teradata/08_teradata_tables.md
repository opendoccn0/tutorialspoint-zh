# Teradata - 表

* * *

关系模型中的表被定义为数据的集合。它们表示为行和列。

## 表格类型

类型 Teradata 支持不同类型的表。

*   **永久表**- 这是默认表，它包含用户插入的数据并永久存储数据。

*   **易失性表**- 插入易失性表的数据仅在用户会话期间保留。表和数据在会话结束时被删除。这些表主要用于保存数据转换过程中的中间数据。

*   **全局临时表**- 全局临时表的定义是持久的，但表中的数据在用户会话结束时被删除。

*   **派生表**- 派生表保存查询中的中间结果。它们的生命周期是在创建、使用和删除它们的查询内。

### 集合与多重集

Teradata 根据重复记录的处理方式将表分类为 SET 或 MULTISET 表。定义为 SET 表的表不存储重复记录，而 MULTISET 表可以存储重复记录。

| 先生编号 | 表命令和说明 |
| 1 | [创建表](/teradata/teradata_create_table.htm)CREATE TABLE 命令用于在 Teradata 中创建表。 |
| 2 | [修改表](/teradata/teradata_alter_table.htm)ALTER TABLE 命令用于在现有表中添加或删除列。 |
| 3 | [掉落表](/teradata/teradata_drop_table.htm)DROP TABLE 命令用于删除表。 |