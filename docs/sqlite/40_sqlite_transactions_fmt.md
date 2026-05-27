# SQLite - 事务

事务是针对数据库执行的工作单元。事务是以逻辑顺序完成的工作单元或序列，无论是由用户手动方式还是由某种数据库程序自动完成。

事务是对数据库的一个或多个更改的传播。例如，如果您正在创建、更新或删除表中的记录，那么您正在对表执行事务。控制事务以确保数据完整性并处理数据库错误非常重要。

实际上，您会将许多 SQLite 查询组合到一个组中，并将所有这些查询作为事务的一部分一起执行。

## 事务的属性

事务具有以下四个标准属性，通常用缩写 ACID 表示。

*   **原子性** - 确保工作单元内的所有操作均成功完成；否则，事务将在故障点中止，并且先前的操作将回滚到之前的状态。
*   **一致性** - 确保数据库在成功提交事务后正确更改状态。
*   **隔离** - 使事务能够独立运行且彼此透明。
*   **持久性** - 确保已提交事务的结果或效果在系统发生故障时仍然存在。

## 事务控制

以下是用于控制事务的命令：

*   `BEGIN TRANSACTION` - 开始事务。
*   `COMMIT` - 要保存更改，您也可以使用 `END TRANSACTION` 命令。
*   `ROLLBACK` - 回滚更改。

事务控制命令仅与 DML 命令 `INSERT`、`UPDATE` 和 `DELETE` 一起使用。创建表或删除表时不能使用它们，因为这些操作会自动提交到数据库中。

### BEGIN TRANSACTION 命令

事务可以使用 `BEGIN TRANSACTION` 或简单的 `BEGIN` 命令启动。此类事务通常会持续到遇到下一个 `COMMIT` 或 `ROLLBACK` 命令为止。但是，如果数据库关闭或发生错误，事务也会回滚。以下是启动事务的简单语法。

```
BEGIN;
or 
BEGIN TRANSACTION;
```

### COMMIT 命令

`COMMIT` 命令是事务命令，用于将事务调用的更改保存到数据库。

`COMMIT` 命令将自上次 `COMMIT` 或 `ROLLBACK` 命令以来的所有事务保存到数据库。

以下是 `COMMIT` 命令的语法。

```
COMMIT;
or
END TRANSACTION;
```

### ROLLBACK 命令

`ROLLBACK` 命令是用于撤消尚未保存到数据库的事务的事务命令。

`ROLLBACK` 命令只能用于撤消自上次发出 `COMMIT` 或 `ROLLBACK` 命令以来的事务。

以下是 `ROLLBACK` 命令的语法。

```
ROLLBACK;
```

### 例子

考虑具有以下记录的 COMPANY 表。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

现在，让我们启动一个事务并从表中删除 `AGE = 25` 的记录。然后，使用 `ROLLBACK` 命令撤消所有更改。

```
sqlite> BEGIN;
sqlite> DELETE FROM COMPANY WHERE AGE = 25;
sqlite> ROLLBACK;
```

现在，如果您检查 COMPANY 表，它仍然有以下记录：

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

让我们启动另一个事务并从表中删除 `AGE = 25` 的记录，最后我们使用 `COMMIT` 命令提交所有更改。

```
sqlite> BEGIN;
sqlite> DELETE FROM COMPANY WHERE AGE = 25;
sqlite> COMMIT;
```

如果您现在检查 COMPANY 表仍然有以下记录：

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
3           Teddy       23          Norway      20000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```