# SQLite - 触发器

* * *

SQLite `触发器`是数据库回调函数，当指定的数据库事件发生时自动执行/调用。以下是有关 SQLite 触发器的要点 -

*   可以指定 SQLite 触发器在特定数据库表发生 `DELETE`、`INSERT` 或 `UPDATE` 时触发，或者在表的一个或多个指定列上发生 `UPDATE` 时触发。

*   目前，SQLite 仅支持 `FOR EACH ROW` 触发器，而不支持 `FOR EACH STATEMENT` 触发器。因此，显式指定 `FOR EACH ROW` 是可选的。

*   `WHEN` 子句和触发器操作都可以使用`NEW.column-name`和`OLD.column-name`形式的引用来访问正在插入、删除或更新的行的元素，其中 `column-name` 是来自与触发器关联的表。

*   如果提供了 `WHEN` 子句，则仅对 `WHEN` 子句为 true 的行执行指定的 SQL 语句。如果未提供 `WHEN` 子句，则对所有行执行 SQL 语句。

*   `BEFORE` 或 `AFTER` 关键字确定何时执行与插入、修改或删除关联行相关的触发器操作。

*   当与触发器关联的表被删除时，触发器会自动删除。

*   要修改的表必须与触发器附加到的表或视图存在于同一数据库中，并且必须仅使用 `tablename` 而不是 `database.tablename`。

*   可以在触发器程序中使用特殊的 SQL 函数 `RAISE()` 来引发异常。

## 句法

以下是创建触发器的基本语法。

```
CREATE TRIGGER trigger_name [BEFORE|AFTER] event_name 
ON table_name
BEGIN
 -- Trigger logic goes here....
END;
```

这里，`event_name` 可以是对上述表 `table_name` 的 `INSERT`、`DELETE` 和 `UPDATE` 数据库操作。您可以选择在表名称后指定 `FOR EACH ROW`。

以下是针对表的一个或多个指定列的 `UPDATE` 操作创建触发器的语法。

```
CREATE TRIGGER trigger_name [BEFORE|AFTER] UPDATE OF column_name 
ON table_name
BEGIN
   -- Trigger logic goes here....
END;
```

## 例子

让我们考虑这样一种情况，我们希望对插入到 `COMPANY` 表中的每条记录进行审计试验，我们新创建的表如下（如果已经有 `COMPANY` 表，则删除它）。

```
sqlite> CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
);
```

为了保持审计试验，我们将创建一个名为 `AUDIT` 的新表，只要 `COMPANY` 表中有新记录的条目，日志消息就会插入其中。

```
sqlite> CREATE TABLE AUDIT(
   EMP_ID INT NOT NULL,
   ENTRY_DATE TEXT NOT NULL
);
```

这里，`ID` 是审计记录 ID，`EMP_ID` 是来自 `COMPANY` 表的 ID，`DATE` 将保留在 `COMPANY` 表中创建记录时的时间戳。现在让我们在 `COMPANY` 表上创建一个触发器，如下所示 -

```
sqlite> CREATE TRIGGER audit_log AFTER INSERT 
ON COMPANY
BEGIN
   INSERT INTO AUDIT(EMP_ID, ENTRY_DATE) VALUES (new.ID, datetime('now'));
END;
```

现在，我们将开始实际工作，让我们开始在 `COMPANY` 表中插入记录，这将导致在 `AUDIT` 表中创建审核日志记录。在 `COMPANY` 表中创建一条记录，如下所示 -

```
sqlite> INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY)
VALUES (1, 'Paul', 32, 'California', 20000.00 );
```

这将在 `COMPANY` 表中创建一条记录，如下所示 -

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
```

同时，`AUDIT` 表中将创建一条记录。该记录是触发器的结果，我们在 `COMPANY` 表中的 `INSERT` 操作中创建了该触发器。同样，您可以根据您的要求在 `UPDATE` 和 `DELETE` 操作上创建触发器。

```
EMP_ID      ENTRY_DATE
----------  -------------------
1           2013-04-05 06:26:00
```

## 上市触发器

您可以列出 `sqlite_master` 表中的所有触发器，如下所示 -

```
sqlite> SELECT name FROM sqlite_master
WHERE type = 'trigger';
```

上面的 SQLite 语句将仅列出一项，如下所示 -

```
name

audit_log
```

如果要列出特定表上的触发器，请使用带有表名的 `AND` 子句，如下所示 -

```
sqlite> SELECT name FROM sqlite_master
WHERE type = 'trigger' AND tbl_name = 'COMPANY';
```

上面的 SQLite 语句也只会列出一项，如下所示 -

```
name

audit_log
```

## 丢弃触发器

以下是 `DROP` 命令，可用于删除现有触发器。

```
sqlite> DROP TRIGGER trigger_name;
```