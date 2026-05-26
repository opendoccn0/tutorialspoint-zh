# Python 和 MySQL - 概述

***

数据库接口的 Python 标准是 Python DB-API。大多数 Python 数据库接口都遵循此标准。

您可以为您的应用程序选择正确的数据库。Python 数据库 API 支持广泛的数据库服务器，例如 -

*   虻
*   数据库管理
*   MySQL
*   PostgreSQL
*   微软SQL服务器2000
*   信息系统
*   英特贝斯
*   甲骨文
*   赛贝斯

以下是可用的 Python 数据库接口的列表：[Python 数据库接口和 API](https://wiki.python.org/moin/DatabaseInterfaces)。您必须为需要访问的每个数据库下载单独的 DB API 模块。例如，如果您需要访问 Oracle 数据库以及 MySQL 数据库，则必须同时下载 Oracle 和 MySQL 数据库模块。

DB API 提供了尽可能使用 Python 结构和语法来处理数据库的最低标准。该 API 包括以下内容 -

*   导入 API 模块。
*   获取与数据库的连接。
*   发出 SQL 语句和存储过程。
*   关闭连接

## MySQL数据库

`MySQLdb` 是一个用于从 Python 连接到 MySQL 数据库服务器的接口。它实现了 Python 数据库 API v2.0，并构建在 MySQL C API 之上。