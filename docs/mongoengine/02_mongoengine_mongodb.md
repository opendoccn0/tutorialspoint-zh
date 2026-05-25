# MongoEngine——MongoDB

* * *

NoSQL 数据库在过去十年中越来越受欢迎。在当今的实时 Web 应用程序世界中，移动和嵌入式设备正在生成大量数据。传统的关系型数据库（如Oracle、MySQL等）不适合字符串。此类数据的处理也很困难，因为它们具有固定和预定义的模式，并且不可扩展。NOSQL数据库具有灵活的模式，并以分布式方式存储在大量的社区服务器上。

NOSQL 数据库根据数据组织进行分类。MongoDB 是一种流行的文档存储 NOSQL 数据库。MongoDB 数据库的基本组成部分称为文档。文档是以 JSON 格式存储的键值对的集合。集合中存储了多个文档。集合可以被视为类似于任何关系数据库中的表，文档可以被视为表中的行。但是，应该注意的是，由于 MongoDB 是无模式的，集合的每个文档中的键值对数量不必相同。

MongoDB由MongoDB Inc.开发。它是一个通用的、基于分布式文档的数据库。它有企业版和社区版。适用于 Windows 操作系统的最新社区版本可以从[https://fastdl.mongodb.org/win32/mongodb-win32-x86_64-2012plus-4.2.6-signed.msi](https://fastdl.mongodb.org/win32/mongodb-win32-x86_64-2012plus-4.2.6-signed.msi)下载。

在您选择的文件夹中安装 MongoDB，并使用以下命令启动服务器 -

```
D:\mongodb\bin>mongod

```

服务器现在已准备好在端口 27017 接收传入连接请求。MongoDB 数据库存储在 bin/data 目录中。可以通过上述命令中的 –dbpath 选项更改此位置。

在另一个命令终端中，使用以下命令启动 MongoDB 控制台 -

```
D:\mongodb\bin>mongo

```

MongoDB 提示符类似于我们通常在 MySQL 或 SQLite 终端中看到的提示符。所有数据库操作（例如创建数据库、插入文档、更新和删除以及检索文档）都可以在控制台内完成。

```
E:\mongodb\bin>mongo
MongoDB shell version v4.0.6
connecting to: mongodb://127.0.0.1:27017/?gssapiServiceName=mongodb
Implicit session: session { "id" : UUID("0d848b11-acf7-4d30-83df-242d1d7fa693") }
MongoDB server version: 4.0.6
---
>

```

使用的默认数据库是 test。

```
> db
Test

```

使用“use”命令，任何其他数据库都会设置为当前数据库。如果指定的数据库不存在，则创建新的数据库。

```
> use mydb
switched to db mydb

```

请参阅我们关于 MongoDB 的详细教程：[https://www.tutorialspoint.com/mongodb/index.htm](https://www.tutorialspoint.com/mongodb/index.htm)。