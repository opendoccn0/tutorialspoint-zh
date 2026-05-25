# ArangoDB - 命令行

* * *

在本章中，我们将讨论 Arangosh 如何作为 ArangoDB 的命令行工作。我们将从学习如何添加数据库用户开始。

**注意**- 请记住数字键盘可能无法在 Arangosh 上使用。

让我们假设用户是“harry”，密码是“hpwdb”。

```
127.0.0.1:8529@_system> require("org/arangodb/users").save("harry", "hpwdb");

```

### 输出

```
{
   "user" : "harry",
   "active" : true,
   "extra" : {},
   "changePassword" : false,
   "code" : 201
}

```