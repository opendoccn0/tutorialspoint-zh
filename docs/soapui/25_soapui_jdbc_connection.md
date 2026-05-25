# SoapUI - JDBC 连接

* * *

SoapUI 允许使用称为 JDBC 请求的 TestStep 来管理数据库操作。

**步骤 1** - 右键单击​​ TestStep 并选择添加步骤 → JDBC 请求。

![JDBC 请求](img/960ada9f9f30d8b222729c90e70fb221.png)

**步骤 2** - 输入步骤名称并单击“确定”。

![新的一步](img/84f3ebad6b082373381ee648335bceb8.png)

添加了 JDBC 步骤。双击步骤，将打开 JDBC 向导。

![JDBC向导](img/11efad44e564889662f3dd5e73092072.png)

要创建 JDBC 连接，用户需要提供有效的驱动程序和连接字符串。这些参数用于标识数据库的类型并创建使用数据库的连接。

对于 MySQL，数据库驱动程序可以是**com.mysql.jdbc.Driver**。同样，对于其他数据库，也有一个预定义的驱动程序，可以通过数据库的文档部分找到。

**步骤 3** - 连接字符串应采用以下格式 -

```
Jdbc:mysql://[host]:[port]/[database]?[property][=value] 

```

这里，属性是用户名和密码以及连接数据库所需的其他参数。

例如，

```
jdbc:mysql://localhost:8089/xxx_DB?user=root&password=root 

```

**步骤 4** - 单击测试连接。连接成功时，将显示 SUCCESS，否则提供失败的详细信息。

![测试连接](img/ea481260994e280ee2348dab4a4da16c.png)