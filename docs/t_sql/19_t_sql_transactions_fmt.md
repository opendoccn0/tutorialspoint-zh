# T-SQL - 事务

事务是针对数据库执行的工作单元。事务是以逻辑顺序完成的工作单元或序列，无论是由用户手动方式还是由某种数据库程序自动完成。

事务是对数据库的一个或多个更改的传播。例如，如果您正在创建一条记录或更新一条记录或从表中删除一条记录，那么您正在对表执行事务。控制事务以确保数据完整性并处理数据库错误非常重要。

实际上，您会将许多 SQL 查询组合到一个组中，并将所有这些查询作为事务的一部分一起执行。

## 交易的属性

事务具有以下四个标准属性，通常由缩写词 ACID 指代 -

*   `Atomics性` - 确保工作单元内的所有操作均成功完成；否则，事务将在故障点中止，并且之前的操作将回滚到之前的状态。
*   一致性 - 确保数据库在成功提交事务后正确更改状态。
*   隔离 - 使事务能够独立运行且彼此透明。
*   持久性 - 确保已提交事务的结果或效果在系统发生故障时仍然存在。

### 交易控制

有以下命令用于控制事务 -

*   `COMMIT` - 保存更改。
*   `ROLLBACK` - 回滚更改。
*   `SAVEPOINT` - 在事务组中创建要回滚的点。
*   `SET TRANSACTION` - 在事务上放置名称。

事务控制命令仅与 DML 命令 `INSERT`、`UPDATE` 和 `DELETE` 一起使用。创建表或删除表时不能使用它们，因为这些操作会自动提交到数据库中。

为了在 MS SQL Server 中使用事务控制命令，我们必须使用 `begin tran` 或 `begin transaction` 命令开始事务，否则这些命令将不起作用。

## 提交命令

`COMMIT` 命令是事务命令，用于将事务调用的更改保存到数据库。此命令将自上次 `COMMIT` 或 `ROLLBACK` 命令以来的所有事务保存到数据库。

### 句法

以下是 `COMMIT` 命令的语法。

```
COMMIT; 

```

### 例子

考虑具有以下记录的 `CUSTOMERS` 表。

```
ID  NAME       AGE       ADDRESS           SALARY 
1   Ramesh     32        Ahmedabad         2000.00 
2   Khilan     25        Delhi             1500.00 
3   kaushik    23        Kota              2000.00 
4   Chaitali   25        Mumbai            6500.00 
5   Hardik     27        Bhopal            8500.00 
6   Komal      22        MP                4500.00 
7   Muffy      24        Indore            10000.00 

```

以下命令示例将从表中删除 `AGE = 25` 的记录，然后提交数据库中的更改。

```
Begin Tran 
DELETE FROM CUSTOMERS 
   WHERE AGE = 25 
COMMIT 

```

结果，表中的两行将被删除，并且 `SELECT` 语句将产生以下输出。

```
ID  NAME       AGE       ADDRESS           SALARY 
1   Ramesh     32        Ahmedabad         2000.00
3   kaushik    23        Kota              2000.00
5   Hardik     27        Bhopal            8500.00 
6   Komal      22        MP                4500.00 
7   Muffy      24        Indore            10000.00 

```

## 回滚命令

`ROLLBACK` 命令是用于撤消尚未保存到数据库的事务的事务命令。此命令只能用于撤消自上次发出 `COMMIT` 或 `ROLLBACK` 命令以来的事务。

### 句法

以下是 `ROLLBACK` 命令的语法。

```
ROLLBACK

```

### 例子

考虑具有以下记录的 `CUSTOMERS` 表。

```
ID  NAME       AGE       ADDRESS            SALARY 
1   Ramesh     32        Ahmedabad          2000.00 
2   Khilan     25        Delhi              1500.00 
3   kaushik    23        Kota               2000.00 
4   Chaitali   25        Mumbai             6500.00 
5   Hardik     27        Bhopal             8500.00 
6   Komal      22        MP                 4500.00 
7   Muffy      24        Indore             10000.00 

```

以下命令示例将从表中删除 `AGE = 25` 的记录，然后回滚数据库中的更改。

```
Begin Tran 
DELETE FROM CUSTOMERS 
   WHERE AGE = 25; 
ROLLBACK

```

因此，删除操作不会影响表，并且 `SELECT` 语句将产生以下结果。

```
ID  NAME       AGE       ADDRESS          SALARY 
1   Ramesh     32        Ahmedabad        2000.00 
2   Khilan     25        Delhi            1500.00 
3   kaushik    23        Kota             2000.00 
4   Chaitali   25        Mumbai           6500.00 
5   Hardik     27        Bhopal           8500.00 
6   Komal      22        MP               4500.00 
7   Muffy      24        Indore           10000.00 

```

## 保存点命令

`SAVEPOINT` 是事务中的一个点，您可以将事务回滚到某个点，而无需回滚整个事务。

### 句法

以下是 `SAVEPOINT` 命令的语法。

```
SAVE TRANSACTION SAVEPOINT_NAME

```

该命令仅用于在事务语句中创建 `SAVEPOINT`。`ROLLBACK` 命令用于撤消一组事务。

以下是回滚到 `SAVEPOINT` 的语法。

```
ROLLBACK TO SAVEPOINT_NAME

```

在以下示例中，我们将从 `CUSTOMERS` 表中删除三个不同的记录。我们必须在每次删除之前创建一个 `SAVEPOINT`，以便我们可以随时回滚到任何 `SAVEPOINT`，将相应的数据返回到其原始状态。

### 例子

考虑具有以下记录的 `CUSTOMERS` 表 -

```
ID  NAME       AGE       ADDRESS          SALARY 
1   Ramesh     32        Ahmedabad        2000.00 
2   Khilan     25        Delhi            1500.00 
3   kaushik    23        Kota             2000.00 
4   Chaitali   25        Mumbai           6500.00 
5   Hardik     27        Bhopal           8500.00 
6   Komal      22        MP               4500.00 
7   Muffy      24        Indore           10000.00 

```

以下是一系列操作 -

```
Begin Tran 
SAVE Transaction SP1 
Savepoint created. 
DELETE FROM CUSTOMERS WHERE ID = 1  
1 row deleted. 
SAVE Transaction SP2 
Savepoint created. 
DELETE FROM CUSTOMERS WHERE ID = 2 
1 row deleted.
SAVE Transaction SP3 
Savepoint created. 
DELETE FROM CUSTOMERS WHERE ID = 3 
1 row deleted.

```

三个删除已经发生，但是，我们改变了主意并决定回滚到我们标识为 `SP2` 的保存点。因为 `SP2` 是在第一次删除后创建的，所以最后两次删除被撤消 -

```
ROLLBACK Transaction SP2 
Rollback complete. 

```

请注意，自从我们回滚到 `SP2` 以来，仅发生了第一次删除。

```
SELECT * FROM CUSTOMERS 

```

已选择 6 行。

```
ID  NAME       AGE       ADDRESS          SALARY 
2   Khilan     25        Delhi        1500.00 
3   kaushik    23        Kota             2000.00 
4   Chaitali   25        Mumbai           6500.00 
5   Hardik     27        Bhopal           8500.00 
6   Komal      22        MP               4500.00 
7   Muffy      24        Indore           10000.00 

```

## 设置事务命令

`SET TRANSACTION` 命令可用于启动数据库事务。该命令用于指定后续事务的特征。

### 句法

以下是 `SET TRANSACTION` 的语法。

```
SET TRANSACTION ISOLATION LEVEL <Isolationlevel_name>

```