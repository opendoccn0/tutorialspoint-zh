# OrientDB - 恢复数据库

* * *

与RDBMS一样，OrientDB也支持恢复操作。只有从控制台模式才能成功执行此操作。

以下语句是恢复操作的基本语法。

```
orientdb> RESTORE DATABSE <url of the backup zip file>

```

## 例子

您必须仅从控制台模式执行此操作。因此，首先您必须使用以下 OrientDB 命令启动 OrientDB 控制台。

```
$ orientdb

```

然后，连接到相应的数据库以恢复备份。您可以使用以下命令连接到名为 demo 的数据库。

```
orientdb> CONNECT PLOCAL:/opt/orientdb/databases/demo admin admin

```

连接成功后，您可以使用以下命令从“backup-demo.zip”文件恢复备份。执行之前，请确保 backup-demo.zip 文件位于当前目录中。

```
Orientdb {db = demo}> RESTORE DATABASE backup-demo.zip

```

如果此命令成功执行，您将收到一些成功通知以及以下消息。

```
Database restored in 0.26 seconds 

```