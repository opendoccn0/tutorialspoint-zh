# WordPress - 主机传输

* * *

在本章中，我们将研究如何将 WordPress 转移到新的托管平台。

在这里，我们使用 Hostinger 网络托管将 WordPress 网站转移到另一台主机。

只需按照下面给出的简单步骤即可将您的 WordPress 网站转移到另一台主机。

**步骤 (1)** - 保留 WordPress 文件的备份并导出数据库。[我们将在WordPress - 备份和恢复](/wordpress/wordpress_backup_restore.htm)一章中详细研究这一点

**步骤 (2)** - 登录到您的 cPanel 并单击**MySQL 数据库**，如以下屏幕所示。

![WordPress 主机转移](img/a231900d03a3fd7d47266a9b94858332.png)

**步骤 (3)** - 创建一个新的数据库和 MySQL 用户，如以下屏幕所示。该页面有以下字段 -

![WordPress 主机转移](img/5f81625eef280c2df2b8779f824fb167.png)

*   **MySQL 数据库名称**- 输入您的数据库名称。

*   **MySQL 用户名**- 输入您的用户名。

*   **密码**- 设置数据库的密码。

*   **再次密码**- 再次设置与之前相同的密码进行身份验证。

填写所有字段后，单击**“创建”**按钮。

**步骤 (4)** - 您可以查看创建的**MySQL 数据库、用户**和**主机**，如以下屏幕所示。

![WordPress 主机转移](img/d6fe6978f53aee08e6c75c529ad09693.png)

**步骤 (5)** - 单击 + 符号。

![WordPress 主机转移](img/f6b571925abfedfaa8a304d37a3f9a6a.png)

**步骤 (6)** - 单击**phpMyAdmin**。

![WordPress 主机转移](img/f4310dd278879682ef40096d408324d0.png)

**步骤 (7)** - 单击phpMyAdmin 页面上的**导入选项卡。**

![WordPress 主机转移](img/275e9cf8a632b488849997b472204ef7.png)

**步骤 (8)** - 单击**“选择文件”**按钮从系统中选择备份文件，然后单击**“执行”**按钮。

![WordPress 主机转移](img/b3c714335d1e9b88cf45d876cb227d85.png)

**步骤(9)** - 您可以查看上传的数据库表，如下图所示。

![WordPress 主机转移](img/fa61f9611cb2948e0ae6b4df7b5c4e65.png)

**步骤 (10) - 使用文件传输协议 (FileZilla) 上传 WordPress 文件，如****恢复 WordPress 文件**部分中的[WordPress - 备份和恢复](/wordpress/wordpress_backup_restore.htm)一章所示。

 ****步骤 (11) - 编辑 wp-config.php 文件，如**[WordPress - 备份和恢复](/wordpress/wordpress_backup_restore.htm)一章中的恢复 WordPress 文件部分所述。

**步骤 (12)** - 在托管商的网站部分中，单击**自动安装程序**。

![WordPress 主机转移](img/876932cb9021dc140c85d51ab0c481b8.png)

**步骤(13)** - 您可以查看WordPress上传的文件。单击 URL 链接，如下图所示。

![WordPress 主机转移](img/60c8fbbf83bf794cdc83b4f3d5f28947.png)

**步骤(14)** - 您可以查看WordPress的登录页面。

![WordPress 主机转移](img/f722b852d2c4a9fb5be1b91cc9a36a01.png)**