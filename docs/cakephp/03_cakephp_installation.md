# CakePHP - 安装

* * *

在本章中，我们将展示 CakePHP 4.0.3 的安装。我们需要安装的最低 PHP 版本是**PHP 7.3**。

在开始安装 cakePHP 之前，您需要安装 PHP 7.3 和 Composer。

对于**Windows**用户，请安装或更新 PHP 版本 > 7.3 的 WAMP 服务器。

访问[www.wampserver.com/en/download-wampserver-64bits/](http://www.wampserver.com/en/download-wampserver-64bits/)并安装它。

对于 Linux 用户，请参阅 Tutorials Point 网站，网址为[www.tutorialspoint.com/php7/php7_installation_linux.htm](/php7/php7_installation_linux.htm)来安装 PHP 。

## 安装作曲家

转到[https://getcomposer.org/download/](https://getcomposer.org/download/)上的 Composer ，然后根据您计算机的操作系统 (OS) 单击“下载”，然后在您的系统上安装 Composer。将位置添加到 Windows 用户的 PATH 变量中，以便您可以从任何目录使用 Composer。

完成安装 Composer 后，现在让我们开始安装 CakePHP。

## 安装 CakePHP

Windows 用户进入 wamp 所在的文件夹，在 www/ 文件夹中创建一个文件夹**cakephp4/。**

对于 Linux 用户，创建文件夹**var/www/html/**，然后创建文件夹**cakephp4/**。

*   cakephp4/ 是我们要安装 CakePHP 的文件夹。

使用composer执行以下命令 -

```
composer create-project --prefer-dist cakephp/app:4.0.3 cakephp4

```

当命令执行时，您应该看到以下内容 -

![命令执行](img/b9f89b0da08d236e0d1a338a8d68f9a8.png)

安装完成后，使用 localhost 在浏览器中打开您的项目。

其路径是 http://localhost/cakephp。

![Cakephp页面](img/142b93086ffffff740d33ea6a621e008.png)