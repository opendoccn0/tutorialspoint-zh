# PHP 7 - 环境设置

* * *

为了开发和运行 PHP 网页，您的计算机系统上需要安装三个重要组件。

*   **Web 服务器**- PHP 几乎可与所有 Web 服务器软件配合使用，包括 Microsoft 的 Internet 信息服务器 (IIS)，但最常用的是 Apache Server。在这里免费下载 Apache - [http://httpd.apache.org/download.cgi](http://httpd.apache.org/download.cgi)

*   **数据库**- PHP PHP 几乎适用于所有数据库软件，包括 Oracle 和 Sybase，但最常用的是 MySQL 数据库。在这里免费下载 MySQL - [http://www.mysql.com/downloads/](http://www.mysql.com/downloads/)

*   **PHP 解析器**- 为了处理 PHP 脚本指令，必须安装解析器来生成可发送到 Web 浏览器的 HTML 输出。本教程将指导您如何在计算机上安装 PHP 解析器。

## PHP 解析器安装

在继续之前，请务必确保您的计算机上已设置正确的环境以使用 PHP 开发 Web 程序。将以下 php 文件存储在 Apache 的 htdocs 文件夹中。

### phpinfo.php

```
<?php
   phpinfo();
?>

```

在浏览器的地址框中输入以下地址。

```
http://127.0.0.1/phpinfo.php

```

如果显示的页面显示您的 PHP 安装相关信息，则表示您已正确安装 PHP 和 Web 服务器。否则，您必须按照给定的过程在计算机上安装 PHP。

本节将指导您在以下四个平台上安装和配置 PHP -

*   [使用 Apache 在 Linux 或 Unix 上安装 PHP](/php7/php7_installation_linux.htm)

*   [使用 Apache 在 Mac OS X 上安装 PHP](/php7/php7_installation_mac.htm)

*   [使用 IIS 在 Windows NT/2000/XP 上安装 PHP](/php7/php7_installation_windows_iis.htm)

*   [使用 Apache 在 Windows NT/2000/XP 上安装 PHP](/php7/php7_installation_windows_apache.htm)

## 阿帕奇配置

如果您使用 Apache 作为 Web 服务器，那么本节将指导您编辑 Apache 配置文件。

检查此处 - [Apache 服务器中的 PHP 配置](/php7/php7_apache_configuration.htm)

## PHP.INI 文件配置

PHP 配置文件**php.ini**是影响 PHP 功能的最终且直接的方法。

检查此处 - [PHP.INI 文件配置](/php7/php7_ini_configuration.htm)

## Windows IIS 配置

要在 Windows 计算机上配置 IIS，您可以参考随 IIS 一起提供的 IIS 参考手册。