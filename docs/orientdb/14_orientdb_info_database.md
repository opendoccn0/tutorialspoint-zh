# OrientDB - 信息数据库

* * *

本章介绍如何从 OrientDB 命令行获取特定数据库的信息。

以下语句是 Info 命令的基本语法。

```
info

```

**注意**- 您只能在连接到特定数据库后才能使用此命令，并且它将仅检索当前正在运行的数据库的信息。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。我们将从演示数据库中检索基本信息。

您可以使用以下命令来断开数据库连接。

```
orientdb {db = demo}> info

```

如果成功断开连接，您将得到以下输出。

```
Current database: demo (url = plocal:/opt/orientdb/databases/demo)

DATABASE PROPERTIES 
--------------------------------+---------------------------------------------+ 
 NAME                           | VALUE                                       | 
--------------------------------+---------------------------------------------+ 
 Name                           | null                                        | 
 Version                        | 14                                          | 
 Conflict Strategy              | version                                     | 
 Date format                    | yyyy-MM-dd                                  | 
 Datetime format                | yyyy-MM-dd HH:mm:ss                         | 
 Timezone                       | Asia/Kolkata                                | 
 Locale Country                 | IN                                          | 
 Locale Language                | en                                          | 
 Charset                        | UTF-8                                       | 
 Schema RID                     | #0:1                                        | 
 Index Manager RID              | #0:2                                        | 
 Dictionary RID                 | null                                        | 
--------------------------------+---------------------------------------------+

DATABASE CUSTOM PROPERTIES: 
 +-------------------------------+--------------------------------------------+ 
 | NAME                          | VALUE                                      | 
 +-------------------------------+--------------------------------------------+ 
 | strictSql                     | true                                       | 
 +-------------------------------+--------------------------------------------+  
CLUSTERS (collections) 
---------------------------------+-------+-------------------+----------------+ 
 NAME                            | ID    | CONFLICT STRATEGY | RECORDS        | 
---------------------------------+-------+-------------------+----------------+ 

```