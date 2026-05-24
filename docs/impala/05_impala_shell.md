# Impala - 壳牌

* * *

在前面的章节中，我们已经看到了使用cloudera安装Impala及其架构。

*   Impala shell（命令提示符）
*   色调（用户界面）
*   ODBC 和 JDBC（第三方库）

本章介绍如何启动 Impala Shell 以及 shell 的各种选项。

## Impala Shell 命令参考

Impala shell 的命令分为**通用命令、查询特定选项**以及**表和数据库特定选项**，如下所述。

### 通用命令

*   帮助
*   版本
*   历史
*   外壳（或）！
*   连接
*   退出 | 辞职

### 查询具体选项

*   设置/取消设置
*   轮廓
*   解释

### 表和数据库特定选项

*   改变
*   描述
*   降低
*   插入
*   选择
*   展示
*   使用

## 启动 Impala Shell

打开cloudera终端，以超级用户身份登录，然后输入**cloudera**作为密码，如下所示。

```
[cloudera@quickstart ~]$ su
Password: cloudera
[root@quickstart cloudera]#

```

通过输入以下命令启动 Impala shell -

```
[root@quickstart cloudera] # impala-shell 
Starting Impala Shell without Kerberos authentication 
Connected to quickstart.cloudera:21000 
Server version: impalad version 2.3.0-cdh5.5.0 RELEASE 
(build 0c891d79aa38f297d244855a32f1e17280e2129b)
********************************************************************* 

Welcome to the Impala shell. Copyright (c) 2015 Cloudera, Inc. All rights reserved.
(Impala Shell v2.3.0-cdh5.5.0 (0c891d7) built on Mon Nov 9 12:18:12 PST 2015)

Want to know what version of Impala you're connected to? Run the VERSION command to 
find out! 
********************************************************************* 
[quickstart.cloudera:21000] >

```

## Impala – 通用命令

Impala 的通用命令解释如下 -

### 帮助命令

Impala shell 的帮助命令为**您**提供了 Impala 中可用命令的列表 -

```
[quickstart.cloudera:21000] > help;

Documented commands (type help <topic>):
========================================================
compute  describe  insert  set     unset  with  version
connect  explain   quit    show    values use
exit     history   profile select  shell  tip 

Undocumented commands:
========================================= 
alter create desc drop help load summary

```

### 版本命令

**version**命令为您提供 Impala 的当前版本，如下所示。

```
[quickstart.cloudera:21000] > version;
Shell version: Impala Shell v2.3.0-cdh5.5.0 (0c891d7) built on Mon Nov 9 
12:18:12 PST 2015

Server version: impalad version 2.3.0-cdh5.5.0 RELEASE (build 
0c891d79aa38f297d244855a32f1e17280e2129b)

```

### 历史命令

Impala 的历史命令显示 shell 中最近执行的 10 个命令**。****以下是历史**命令的示例。这里我们执行了5个命令，分别是version、help、show、use、history。

```
[quickstart.cloudera:21000] > history;
[1]:version;
[2]:help;
[3]:show databases;
[4]:use my_db;
[5]:history;

```

### 退出/退出命令

**您可以使用quit**或**exit**命令退出 Impala shell ，如下所示。

```
[quickstart.cloudera:21000] > exit; 
Goodbye cloudera

```

### 连接命令

**connect**命令用于连接到给定的 Impala 实例。如果您未指定任何实例，它将连接到默认端口**21000**，如下所示。

```
[quickstart.cloudera:21000] > connect; 
Connected to quickstart.cloudera:21000 
Server version: impalad version 2.3.0-cdh5.5.0 RELEASE (build 
0c891d79aa38f297d244855a32f1e17280e2129b)

```

## Impala 查询特定选项

Impala 的查询特定命令接受查询。它们的解释如下：

### 解释

**解释**命令返回给定查询的执行计划。

```
[quickstart.cloudera:21000] > explain select * from sample;
Query: explain select * from sample
+------------------------------------------------------------------------------------+ 
| Explain String                                                                     | 
+------------------------------------------------------------------------------------+ 
| Estimated Per-Host Requirements: Memory = 48.00MB VCores = 1                       | 
| WARNING: The following tables are missing relevant table and/or column statistics. |
| my_db.customers                                                                    | 
| 01:EXCHANGE [UNPARTITIONED]                                                        | 
| 00:SCAN HDFS [my_db.customers]                                                     | 
| partitions = 1/1 files = 6 size = 148B                                             | 
+------------------------------------------------------------------------------------+ 
Fetched 7 row(s) in 0.17s

```

### 轮廓

profile命令显示有关最近查询**的**低级信息。该命令用于查询的诊断和性能调整。**以下是配置**文件命令的示例。在这种情况下，**profile命令返回****解释**查询的低级信息。

```
[quickstart.cloudera:21000] > profile;

Query Runtime Profile: 
Query (id=164b1294a1049189:a67598a6699e3ab6): 

   Summary: 
      Session ID: e74927207cd752b5:65ca61e630ad3ad
      Session Type: BEESWAX 
      Start Time: 2016-04-17 23:49:26.08148000 End Time: 2016-04-17 23:49:26.2404000 
      Query Type: EXPLAIN 
      Query State: FINISHED 
      Query Status: OK 
      Impala Version: impalad version 2.3.0-cdh5.5.0 RELEASE (build 0c891d77280e2129b) 
      User: cloudera 
      Connected User: cloudera 
      Delegated User: 
      Network Address:10.0.2.15:43870 
      Default Db: my_db 
      Sql Statement: explain select * from sample 
      Coordinator: quickstart.cloudera:22000 
      : 0ns 
      Query Timeline: 167.304ms 
         - Start execution: 41.292us (41.292us) - Planning finished: 56.42ms (56.386ms) 
         - Rows available: 58.247ms (1.819ms) 
         - First row fetched: 160.72ms (101.824ms) 
         - Unregister query: 166.325ms (6.253ms)

   ImpalaServer: 
      - ClientFetchWaitTimer: 107.969ms 
      - RowMaterializationTimer: 0ns

```

## 表和数据库特定选项

下表列出了 Impala 中的表和数据特定选项。

| 先生编号 | 命令与解释 |
| 1 | **改变****alter**命令用于更改 Impala 中表的结构和名称。 |
| 2 | **描述****Impala 的describe**命令给出了表的元数据。它包含列及其数据类型等信息。**描述**命令有**desc**作为快捷方式。 |
| 3 | **降低****drop**命令用于从 Impala 中删除构造，其中构造可以是表、视图或数据库函数。 |
| 4 | **插入**Impala 的插入命令用于**，** 
*   将数据（列）追加到表中。
*   覆盖现有表的数据。
*   覆盖现有表的数据。

 |
| 5 | **选择****select**语句用于对特定数据集执行所需的操作。它指定要在其上完成某些操作的数据集。您可以打印或存储（在文件中）select 语句的结果。 |
| 6 | **展示**Impala的show语句用于显示表、数据库、表等各种构造的元存储**。** |
| 7 | **使用**Impala 的use**语句**用于将当前上下文更改为所需的数据库。 |