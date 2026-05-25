# H2数据库-回滚

* * *

ROLLBACK 是 SQL 语法中的一个命令，用于将事务回滚到保存点或前一个事务。通过使用此命令，我们可以回滚到特定的保存点，也可以回滚到之前执行的事务。

## 句法

ROLLACK 命令有两种不同的语法。

以下是回滚命令的通用语法。

```
ROLLBACK [ TO SAVEPOINT savepointName ] 

```

以下是特定事务的回滚命令的通用语法。

```
ROLLBACK TRANSACTION transactionName 

```

## 实施例1

在此示例中，我们将使用以下命令将当前事务回滚到名为**sp1_test的保存点。**

```
ROLLBACK sp1_test; 

```

上述命令产生以下输出。

```
Rollback successfully 

```

## 实施例2

在以下示例中，我们将使用给定命令回滚名为**tx_test的完整事务。**

```
ROLLBACK TRANSACTION tx_test;

```

上述命令产生以下输出。

```
Rollback successfully 

```