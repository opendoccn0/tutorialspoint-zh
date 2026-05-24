# Yii - 安装

* * *

开始使用 Yii2 最直接的方法是使用 Yii2 团队提供的基本应用程序模板。该模板也可以通过 Composer 工具获得。

**步骤 1** - 在硬盘中找到合适的目录，然后通过以下命令下载 Composer PHAR（PHP 存档）。

```
curl -sS https://getcomposer.org/installer | php

```

**步骤 2** - 然后将此存档移至 bin 目录。

```
mv composer.phar /usr/local/bin/composer

```

**步骤 3** - 安装 Composer 后，您可以安装 Yii2 基本应用程序模板。运行这些命令。

```
composer global require "fxp/composer-asset-plugin:~1.1.1" 
composer create-project --prefer-dist yiisoft/yii2-app-basic helloworld 

```

第一个命令安装 Composer 资产插件，该插件管理**npm**和 Bower 依赖项。**第二个命令将 Yii2 基本应用程序模板安装在名为helloworld**的目录中。

**步骤 4** - 现在打开**helloworld**目录并启动 PHP 内置的 Web 服务器。

```
php -S localhost:8080 -t web

```

**步骤 5** - 然后在浏览器中打开**http://localhost:8080 。**您可以看到欢迎页面。

![欢迎页面](img/78413af3681ed26a30d87f61662c2279.png)