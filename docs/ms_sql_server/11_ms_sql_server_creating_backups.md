# MS SQL Server - 创建备份

* * *

**备份**是数据/数据库等的副本。备份MS SQL Server 数据库对于保护数据至关重要。MS SQL Server 备份主要分为三种类型：完整备份或数据库备份、差异备份或增量备份以及事务日志备份或日志备份。

可以使用以下两种方法之一来备份数据库。

## 方法 1 – 使用 T-SQL

### 完整型

```
Backup database <Your database name> to disk = '<Backup file location + file name>'

```

### 差动型

```
Backup database <Your database name> to 
   disk = '<Backup file location + file name>' with differential

```

### 日志类型

```
Backup log <Your database name> to disk = '<Backup file location + file name>'

```

### 例子

以下命令用于将名为“TestDB”的数据库完整备份到位置“D:\”，备份文件名为“TestDB_Full.bak”

```
Backup database TestDB to disk = 'D:\TestDB_Full.bak'

```

以下命令用于将名为“TestDB”的数据库差异备份到位置“D:\”，备份文件名为“TestDB_diff.bak”

```
Backup database TestDB to disk = 'D:\TestDB_diff.bak' with differential

```

以下命令用于将名为“TestDB”的数据库备份到位置“D:\”，备份文件名为“TestDB_log.trn”

```
Backup log TestDB to disk = 'D:\TestDB_log.trn'

```

## 方法 2 – 使用 SSMS (SQL SERVER Management Studio)

**步骤 1** - 连接到名为“TESTINSTANCE”的数据库实例并展开数据库文件夹，如以下快照所示。

![创建备份](img/4e1d4d493aa1982f783b3d5d9b0e4f3d.png)

**步骤 2** - 右键单击​​“TestDB”数据库并选择任务。单击“备份”，将出现以下屏幕。

![备份](img/313048cf4d64e9fa2cc2c0b2a56e30ff.png)

**步骤 3** - 选择备份类型 (Full\diff\log) 并确保检查将创建备份文件的目标路径。选择左上角的选项以查看以下屏幕。

![备份数据库](img/a163ad8eebb338fb2f6a8b4b95756fa8.png)

**步骤 4** - 单击“确定”创建“TestDB”数据库完整备份，如以下快照所示。

![完整备份](img/91b91904c795518020d105d03b6c914f.png)

![创建备份2](img/7620fd0749f281fbf7ff2aea80498daf.png)