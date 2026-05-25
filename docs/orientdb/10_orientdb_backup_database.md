# OrientDB - 备份数据库

* * *

与 RDBMS 一样，OrientDB 也支持备份和恢复操作。执行备份操作时，会使用ZIP算法将当前数据库的所有文件压缩成zip格式。通过启用自动备份服务器插件，可以自动使用此功能（备份）。

备份数据库或导出数据库是相同的，但是根据过程我们必须知道何时使用备份以及何时使用导出。

在进行备份时，它将创建数据库的一致副本，所有进一步的写入操作都将被锁定并等待完成备份过程。在此操作中，它将创建一个只读备份文件。

如果在备份时需要并发读写操作，则必须选择导出数据库而不是备份数据库。导出不会锁定数据库并允许在导出过程中并发写入。

以下语句是数据库备份的基本语法。

```
./backup.sh <dburl> <user> <password> <destination> [<type>]

```

以下是有关上述语法中的选项的详细信息。

**<dburl>** - 数据库位于本地或远程位置的数据库 URL。

**<user>** - 指定运行备份的用户名。

**<password>** - 提供特定用户的密码。

**<destination>** - 目标文件位置，说明存储备份 zip 文件的位置。

**<type>** - 可选的备份类型。它有两个选项之一。

*   默认值 - 在备份期间锁定数据库。

*   LVM - 在后台使用 LVM 写时复制快照。

## 例子

将位于本地文件系统 /opt/orientdb/databases/demo 中的数据库演示备份到名为 example-demo.zip 的文件中，并位于当前目录中。

您可以使用以下命令来备份数据库演示。

```
$ backup.sh plocal: opt/orientdb/database/demo admin admin ./backup-demo.zip 

```

## 使用控制台

您可以使用 OrientDB 控制台执行相同的操作。在备份特定数据库之前，您必须首先连接到该数据库。您可以使用以下命令连接到名为 demo 的数据库。

```
orientdb> CONNECT PLOCAL:/opt/orientdb/databases/demo admin admin 

```

连接后，您可以使用以下命令将数据库备份到当前目录中名为“backup-demo.zip”的文件中。

```
orientdb {db=demo}> BACKUP DATABASE ./backup-demo.zip 

```

如果此命令成功执行，您将收到一些成功通知以及以下消息。

```
Backup executed in 0.30 seconds 

```