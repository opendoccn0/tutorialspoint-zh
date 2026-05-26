# MongoEngine - MongoDB 指南针

MongoDB 还开发了一个 GUI 工具来处理 MongoDB 数据库。它被称为 MongoDB Compass。它是一个方便的工具，无需手动编写查询即可执行所有 CRUD 操作。它有助于许多活动，例如索引、文档验证等。

从 [https://www.mongodb.com/download-center/compass](https://www.mongodb.com/download-center/compass) 下载社区版 MongoDB Compass 并启动 `MongoDBCompassCommunity.exe`（在启动 Compass 之前确保 MongoDB 服务器正在运行）。通过提供正确的主机和端口号连接到本地服务器。

![数据库](img/6d40ed11028e6d8451752edd9f84c494.png)

当前可用的所有数据库将列出如下 -

![新数据库](img/c1424f0534db70f09e2a4998e35ad712.png)

单击 + 按钮（显示在左面板底部）创建新数据库。

![数据库名称](img/7a93f5cf7f150f1044efde011a41fe34.png)

从列表中选择数据库名称并选择一个集合，如下所示 -

![CSV 或 JSON 文件](img/7eb46536d3528607a97490687bfdc690.png)

您可以直接添加文档或从 CSV 或 JSON 文件导入。

![插入文档](img/bfbc46b09875a00d2139cc0517d99bbb.png)

从“添加数据”下拉列表中选择“插入文档”。

![添加的文档](img/9c08bd497ff7bbf9ea8cea77b2608019.png)

添加的文档将以 JSON、列表或表格形式显示 -

![关系型数据库](img/a9797def4db888f8405d289ba4bb43dd.png)

请注意，就像关系数据库中的表有一个主键一样，MongoDB 数据库中的文档有一个自动生成的名为 `_id` 的特殊键。

MongoDB Inc. 提供了用于连接 MongoDB 数据库的 Python 驱动程序。它称为 `PyMongo`，其用法类似于标准 SQL 查询。

安装 `PyMongo` 模块后，我们需要 `MongoClient` 类的对象来与 MongoDB 服务器交互。

```
from pymongo import MongoClient
client = MongoClient()
```

使用以下语句创建新数据库 -

```
db = client.mydatabase
```

该数据库上的 CRUD 操作是通过 `insert_one()`（或 `insert_many()`）、`find()`、`update()` 和 `delete()` 等方法执行的。`PyMongo` 库的详细讨论可参见 [https://www.tutorialspoint.com/python_data_access/python_mongodb_introduction.htm](https://www.tutorialspoint.com/python_data_access/python_mongodb_introduction.htm)。

然而，Python 的用户定义对象不能存储在数据库中，除非转换为 MongoDB 的数据类型。这就是我们需要 `MongoEngine` 库的地方。