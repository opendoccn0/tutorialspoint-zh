# MS SQL Server - 恢复数据库

* * *

**恢复**是从备份复制数据并将记录的事务应用于数据的过程。恢复是您对备份执行的操作。获取备份文件并将其恢复为数据库。

可以使用以下两种方法之一来完成“恢复数据库”选项。

## 方法 1 – T-SQL

### 句法

```
Restore database <Your database name> from disk = '<Backup file location + file name>'

```

### 例子

以下命令用于恢复名为“TestDB”的数据库，备份文件名为“TestDB_Full.bak”，如果您要覆盖现有数据库，该数据库可在“D:\”位置找到。

```
Restore database TestDB from disk = ' D:\TestDB_Full.bak' with replace

```

如果您使用此恢复命令创建新数据库，并且目标服务器中没有类似的数据路径、日志文件，则使用移动选项，如以下命令。

确保 D:\Data 路径存在，如以下数据和日志文件命令中使用的那样。

```
RESTORE DATABASE TestDB FROM DISK = 'D:\ TestDB_Full.bak' WITH MOVE 'TestDB' TO 
   'D:\Data\TestDB.mdf', MOVE 'TestDB_Log' TO 'D:\Data\TestDB_Log.ldf'

```

## 方法 2 – SSMS（SQL SERVER Management Studio）

**步骤 1** - 连接到名为“TESTINSTANCE”的数据库实例，然后右键单击数据库文件夹。单击“还原数据库”，如以下快照所示。

![Management Studio 测试实例](img/e398180659fcd7e1083329bcab3f7fc4.png)

**步骤 2** - 选择设备单选按钮，然后单击椭圆以选择备份文件，如以下快照所示。

![选择备份设备](img/ce7f9ccc4e5eca58ae25672279cb2664.png)

**步骤 3** - 单击确定，弹出以下屏幕。

![恢复数据库](img/03f068194b3e666144338c40c39a9af5.png)

**步骤 4** - 选择左上角的“文件”选项，如以下快照所示。

![恢复数据库TestDB](img/477d18bcecb2fff29e4bb9258a08aeb1.png)

**步骤 5** - 选择左上角的选项，然后单击确定以恢复“TestDB”数据库，如以下快照所示。

![恢复数据库TestDB](img/23a897a0facf5738a4a9f360e200b563.png)