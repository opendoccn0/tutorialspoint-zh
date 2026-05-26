# MS SQL Server - 登录数据库

登录名是用于访问 SQL Server 的简单凭据。例如，您在登录 Windows 时提供用户名和密码，甚至提供您的电子邮件帐户。此用户名和密码构成凭据。因此，凭据只是用户名和密码。

SQL Server 允许四种类型的登录：

*   基于 Windows 凭据的登录。
*   特定于 SQL Server 的登录名。
*   映射到证书的登录名。
*   映射到非对称密钥的登录名。

在本教程中，我们对基于 Windows 凭据的登录和特定于 SQL Server 的登录感兴趣。

基于 Windows 凭据的登录允许您使用 Windows 用户名和密码登录 SQL Server。如果您需要创建自己的凭据（用户名和密码），您可以创建特定于 SQL Server 的登录名。

要创建、更改或删除 SQL Server 登录名，您可以采用以下两种方法之一：

*   使用 `SQL Server Management Studio`。
*   使用 `T-SQL` 语句。

以下方法用于创建登录：

## 第一种方法 – 使用 SQL Server Management Studio

**步骤 1** - 连接到 SQL Server 实例后，展开`登录`文件夹，如以下快照所示。

![登录数据库](img/d86d32d8a89516a82a8cabf2c3b52db0.png)

**步骤 2** - 右键单击“登录”，然后单击“新建登录”，将打开以下屏幕。

![登录 新用户](img/99a55a23ac45a685263a900d37a630e3.png)

**步骤 3** - 填写`登录名`、`密码`和`确认密码`列，如上屏幕所示，然后单击确定。

将创建登录名，如下图所示。

![测试登录](img/2ef7a28eccbfb61b0621e9d4b73e77a2.png)

## 第二种方法 – 使用 T-SQL 脚本

```
Create login yourloginname with password='yourpassword'
```

要使用 `TestLogin` 和密码 `'P@ssword'` 创建登录名，请运行以下查询。

```
Create login TestLogin with password='P@ssword'
```