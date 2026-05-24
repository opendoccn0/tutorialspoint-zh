# Symfony - REST 版

* * *

在任何现代应用程序中，REST 服务都是核心基本构建块之一。无论是基于 Web 的应用程序还是流畅的移动应用程序，前端通常都是为后端 REST 服务设计良好的界面。Symfony REST 版本提供了一个现成的模板来启动我们基于 REST 的 Web 应用程序。

让我们学习如何使用 Symfony REST 版本安装模板 REST 应用程序。

**步骤 1** - 使用以下命令下载 Symfony REST 版本。

```
composer create-project gimler/symfony-rest-edition --stability=dev path/to/install

```

这将下载 Symfony REST 版本。

**步骤 2** - 尝试通过询问一些问题来配置它。对于除数据库之外的所有问题，请选择默认答案。对于数据库，选择 pdo_sqlite。如果尚未安装，您可能需要启用 PHP 的 sqlite 扩展。

**步骤 3** - 现在，使用以下命令运行应用程序。

```
php app/console server:run

```

**步骤 4** - 最后，使用 http://localhost:8000/ 在浏览器中打开应用程序。

它将产生以下结果 -

![可用注释](img/346f88d1af17db03298dcbc265186720.png)