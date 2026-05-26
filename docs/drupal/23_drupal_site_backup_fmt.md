# Drupal - 站点备份

在本章中，我们将学习 Drupal 中的**站点备份。**它有助于备份文件和数据库文件。

- 在 Drupal 中备份文件
- 在 Drupal 中备份数据库

## 在 Drupal 中备份文件

要获取 Drupal 的备份文件，您需要在系统上安装 `FileZilla Client`。

以下是 Drupal 中文件备份的简单步骤 -

**步骤 1** - 打开 `FileZilla` 客户端，如以下屏幕所示。

![Drupal站点备份](img/2e1cfc9d262fcd51d1a7e9ca921ccc65.png)

**步骤 2** - 输入您用于登录 `cPanel` 的**主机、用户名、密码**和**端口。**

![Drupal站点备份](img/08eb36fdb1f8b823b223c396c30e904d.png)

填写所有字段后，单击**“快速连接”**按钮。

**步骤 3** - 您将在右侧看到 Drupal 站点的所有文件和文件夹，如以下屏幕所示。

![Drupal站点备份](img/c93488f21ea5ec627e64a1109f9bc7d8.png)

**步骤 4** - 选择所有文件和文件夹，然后右键单击鼠标，单击**“下载”**选项。

![Drupal站点备份](img/36be6f97e50f80f2f60b50507a2dea23.png)

从 `cPanel` 下载 Drupal 文件后，它将保存在您的系统上。

## 在 Drupal 中备份数据库

以下是 Drupal 中数据库备份的简单步骤 -

**步骤 1** - 在浏览器中输入路径 `http://localhost/phpmyadmin`。您将看到以下屏幕。

![Drupal站点备份](img/4f8a5103d03e3eee10c6ae8463fddc1a.png)

**步骤 2** - 单击您为 Drupal 创建的数据库名称 `drupal`。

![Drupal站点备份](img/954bd0c65e16abeea74575fd90bf4312.png)

**步骤 3** - 单击数据库 `drupal` 后，它将打开以下页面，单击**“导出”**选项卡。

![Drupal站点备份](img/0a55e57f220a56630fe5f690744cb714.png)

**步骤 4** - 接下来，您将找到两种导出数据库的方法，即“**快速**”和**“自定义”**。选择任一方法并单击**“Go”**按钮。

![Drupal站点备份](img/d39cd8cfbea75ffa36153c38626ef4cd.png)

导出数据库文件后，它将保存在您的系统上。