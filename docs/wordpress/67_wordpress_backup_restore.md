# WordPress - 备份和恢复

* * *

在本章中，我们将学习如何在 WordPress 中**备份和恢复**文件和数据库。在 WordPress 中，备份分为两个部分，例如 -

*   WordPress 文件备份
*   WordPress 数据库备份
*   WordPress 文件恢复
*   WordPress 数据库恢复

## WordPress 文件备份

要获取 WordPress 的备份文件，您需要在系统上安装 FileZilla 客户端。

以下是在 WordPress 中进行文件备份操作的简单步骤 -

**步骤 (1)** - 打开 FileZilla 客户端，如以下屏幕截图所示。

![WordPress 备份和恢复](img/6f8c2689e76785e3d623408802b23618.png)

**步骤 (2)** - 输入您用于登录 cPanel 的**主机、用户名、密码**和**端口。**

![WordPress 备份和恢复](img/288e30b11e7a9afde92186dbcfd6712c.png)

填写所有字段后，单击**“快速连接”**按钮。

**步骤 (3)** - 您将在右侧看到 WordPress 网站的所有文件和文件夹，如以下屏幕所示。

![WordPress 备份和恢复](img/b2894a32b289bcd92666209171862a3d.png)

**步骤 (4)** - 选择所有文件和文件夹，然后右键单击鼠标，然后单击**“下载”**。

![WordPress 备份和恢复](img/dc8e607c225e82a26153ebb135fb84bd.png)

从 cPanel 下载 WordPress 文件后，它将保存在您的系统上。

## WordPress 数据库备份

以下是在 WordPress 中备份数据库的简单步骤 -

**步骤 (1)** -在浏览器中输入路径*http://localhost/phpmyadmin 。*您将看到以下屏幕。

![WordPress 备份和恢复](img/ab00e21a40b1a26d97631a94440b3042.png)

**步骤 (2)** - 单击您为 WordPress 创建的数据库名称“wordpress”。

![WordPress 备份和恢复](img/8d4f56660fb494be27b10b1558e79c49.png)

**步骤(3)** - 点击数据库*wordpress*后，将打开以下页面。单击**导出**选项卡。

![WordPress 备份和恢复](img/a7f4890f232f11ebfe245bdb486681db.png)

**步骤(4)** - 您将获得两种导出数据库的方法，即**快速**和**自定义**。选择任意一种方法并单击**“Go”**按钮。

![WordPress 备份和恢复](img/6188046d9c74d781d4b64c64f0911cc7.png)

导出数据库文件后，它将保存在您的系统上。

## 恢复 WordPress 文件

以下是使用 ftp 恢复 WordPress 中的文件的简单步骤 -

**步骤 (1)** - 打开 FileZilla 客户端并使用 ftp 登录您的站点，如以下屏幕所示。

![WordPress 备份和恢复](img/4945439588b65f405bcc443056056ce3.png)

**步骤 (2)** - 打开 ftp 中的本地目录并将所有 WordPress 文件上传到您的网站，如以下屏幕所示。

![WordPress 备份和恢复](img/becaf1688c742e24528bf2e3b9e49629.png)

**步骤 (3)** - 然后，转到**您的 WordPress 文件夹 → wp-config.php**文件。在编辑之前复制并重命名**wp-config.php**文件，如果出现错误，您可以恢复该文件。

打开**wp-config.php**文件并找到以下代码。

```
define('DB_NAME', 'db_name');

```

将 db_name 替换为您创建的数据库名称。

```
define('DB_USER', 'db_user');

```

将 db_user 替换为您的 MySql 用户名。

```
define('DB_PASSWORD', 'db_password');

```

将 db_password 替换为您的 MySql 密码。

编辑后保存您的 wp-config 文件并通过 ftp 将其上传到您的 WordPress 站点。

## 恢复 WordPress 数据库

以下是在 WordPress 中恢复数据库的步骤 -

**步骤 (1)** -在浏览器中输入路径*http://localhost/phpmyadmin 。*将弹出以下屏幕。

![WordPress 备份和恢复](img/d31b18c55f447600101b61cde30dbb4d.png)

您可以创建新数据库或将备份导入现有数据库中。

在这里，我们将创建一个新的数据库名称，即**new_wordpress**，然后单击**“创建”**按钮。

**步骤 (2)** - 您可以查看创建的数据库，如下图所示。单击数据库名称**new_wordpress**。

![WordPress 备份和恢复](img/2039ca53c5fb7da66ea75efabf6323f0.png)

**步骤 (3)** - 单击**“导入”**。

![WordPress 备份和恢复](img/69a6d023a4ab797575c53de9f8d79bdb.png)

**步骤 (4)** - 单击**“选择文件”**按钮从系统中选择备份文件。上传sql文件后，选择格式为**SQL，**如下图所示。

![WordPress 备份和恢复](img/451dfd38433a06b178e880cd408a243d.png)

单击**“执行”**按钮。

**步骤(5)** - 单击Go后，sql文件上传成功后您将收到一条消息。

![WordPress 备份和恢复](img/f09cc3de384ec8285da71b2646c0a567.png)