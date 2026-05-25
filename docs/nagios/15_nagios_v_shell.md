# Nagios - V Shell

* * *

V-Shell 是用 PHP 编写的 Nagios Core 的轻量级 Web 界面。它易于安装和使用，是 Nagios 输出的替代品。VShell 的前端位于 AngularJs 上，因此设计响应灵敏且现代。它提供快速搜索功能和由 CodeIgniter 提供支持的 RESTful API。

Nagios VShell 与 Nagios XI 和 Nagios Core 3.x 兼容。它需要 php 5.3 或更高版本，系统中安装 php-cli 和 apache。让我们看看如何安装 Nagios VShell。

**步骤 1** - 转到 tmp 目录并下载 vshell tar 文件。

```
cd /tmp
wget http://assets.nagios.com/downloads/exchange/nagiosvshell/vshell.tar.gz

```

![焦油文件](img/680b90ed1277915783573005b7d801ca.png)

**步骤 2** - 提取 tar 文件。

```
tar zxf vshell.tar.gz

```

**步骤 3** - 转到 vshell 目录并授予 install.php 文件可执行权限。最后，运行安装脚本。

```
cd vshell
chmod +x install.php
./install.php

```

![安装脚本](img/f1180cda1550d52ac48ccee5d1d80c0a.png)

**步骤 4** - 现在在浏览器中访问[https://192.168.56.101/vshell ，使用 nagiosadmin 登录，您的 Vshell 将出现。](https://192.168.56.101/vshell)

![纳吉奥斯管理员](img/d0f5f68ce9141ac4b67491234f318cea.png)