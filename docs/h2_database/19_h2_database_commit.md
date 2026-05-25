# H2 数据库 - 提交

* * *

COMMIT 是来自 SQL 语法的命令，用于提交事务。我们可以提交特定的事务，也可以提交当前执行的事务。

## 句法

COMMIT 命令有两种不同的语法。

以下是提交当前事务的提交命令的通用语法。

```
COMMIT [ WORK ] 

```

以下是提交特定事务的提交命令的通用语法。

```
COMMIT TRANSACTION transactionName

```

## 实施例1

在此示例中，让我们使用以下命令提交当前事务。

```
COMMIT

```

上述命令产生以下输出。

```
Committed successfully

```

## 实施例2

在此示例中，我们将使用以下命令提交名为**tx_test**的事务。

```
COMMIT TRANSACTION tx_test;

```

上述命令产生以下输出。

```
Committed successfully 

```