# MS SQL Server - 创建用户

* * *

用户是指MS SQL Server数据库中用于访问数据库的帐户。

可以使用以下两种方法之一创建用户。

## 方法 1 – 使用 T-SQL

### 句法

```
Create user <username> for login <loginname>

```

### 例子

要创建用户名“TestUser”并映射到 TestDB 数据库中的登录名“TestLogin”，请运行以下查询。

```
create user TestUser for login TestLogin

```

其中“TestLogin”是作为登录创建的一部分创建的登录名

## 方法 2 – 使用 SSMS (SQL Server Management Studio)

**注意**- 首先，在创建用户帐户之前，我们必须使用任何名称创建登录名。

让我们使用名为“TestLogin”的登录名。

**步骤 1** - 连接 SQL Server 并展开数据库文件夹。然后展开名为“TestDB”的数据库，我们将在其中创建用户帐户并展开安全文件夹。右键单击用户，然后单击新用户即可看到以下屏幕。

![数据库用户新建](img/369fc92263c9f4b623f36d57ece68fed.png)

**步骤 2** - 在用户名字段中输入“TestUser”，然后单击椭圆以选择名为“TestLogin”的登录名，如以下快照所示。

![测试用户](img/83f94f21f5983a250a4fe48c90508c70.png)

**步骤 3** - 单击“确定”以显示登录名。再次单击“确定”以创建“TestUser”用户，如以下快照所示。

![创建用户](img/5ff99be9ad9583421cff5beaaa05f89c.png)