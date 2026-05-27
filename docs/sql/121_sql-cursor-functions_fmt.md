# SQL - 游标函数

* * *

在 SQL Server 中，游标是一种数据库对象，它使我们能够一次检索和修改单个行中的数据。游标实际上就是行指针。它总是与 SELECT 语句一起使用。通常，它由一组 SQL 语句组成，这些语句一次循环访问一组行中的每一行。

所有游标函数都是不确定的。换句话说，即使使用相同的输入值集，这些函数在调用时也不会提供相同的结果。

### 功能一览

以下是返回有关 SQL 服务器中游标信息的标量函数列表 -

| 先生。 | 功能说明 |
| 1 | [@@CURSOR_ROWS](/sql/sql-cursor-functions-cursor-rows.htm) 用于确定当前游标中的行数。 |
| 2 | [@@FETCH_STATUS](/sql/sql-cursor-functions-fetch-status.htm) 用于检索最近打开的游标的当前获取状态。 |
| 3 | [光标状态](/sql/sql-cursor-functions-cursor-status.htm) 用于确定当前光标的状态。 |