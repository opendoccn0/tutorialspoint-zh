# MS SQL Server - 选择数据库

* * *

在继续使用以下任何方法之前，请根据您的操作选择数据库。

## 方法 1 – 使用 SQL Server Management Studio

### 例子

要运行查询来选择名为“msdb”的数据库上的备份历史记录，请选择 msdb 数据库，如以下快照所示。

![选择数据库](img/d006a978b938539f80a843067604699d.png)

## 方法 2 – 使用 T-SQL 脚本

```
Use <your database name>

```

### 例子

要运行查询来选择名为“msdb”的数据库上的备份历史记录，请通过执行以下查询来选择 msdb 数据库。

```
Exec use msdb

```

查询将打开 msdb 数据库。您可以执行以下查询来选择备份历史记录。

```
Select * from backupset

```