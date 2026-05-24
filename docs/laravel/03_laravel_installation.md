# Laravel - 安装

* * *

为了管理依赖关系，Laravel 使用**Composer**。在安装 Laravel 之前，请确保您的系统上安装了 Composer。在本章中，您将看到 Laravel 的安装过程。

您必须按照下面给出的步骤将 Laravel 安装到您的系统上 -

**步骤 1** - 访问以下 URL 并下载 Composer 将其安装在您的系统上。

[https://getcomposer.org/download/](https://getcomposer.org/download/)

**步骤 2** - 安装 Composer 后，通过在命令提示符中键入 Composer 命令来检查安装情况，如以下屏幕截图所示。

![作曲家](img/ac5b61b998829b268d720f928c4bbb2c.png)

**步骤 3** - 在系统中的任何位置为新的 Laravel 项目创建一个新目录。之后，移动到创建新目录的路径并在其中键入以下命令来安装 Laravel。

```
composer create-project laravel/laravel –-prefer-dist

```

现在，我们将重点关注5.7版本的安装。在 Laravel 5.7 版本中，您可以通过键入以下命令来安装完整的框架 -

```
composer create-project laravel/laravel test dev-develop

```

命令的输出如下所示 -

![作曲家创建项目](img/fa0cd1ef212ab8ea3dbb2b40ab187be1.png)

Laravel框架可以直接使用包含最新框架的develop分支安装。

**步骤 4** - 上面的命令将在当前目录中安装 Laravel。执行以下命令启动 Laravel 服务。

```
php artisan serve

```

**步骤 5** - 执行上述命令后，您将看到如下所示的屏幕 -

![行政人员](img/08a5b6a55370f609347447ae0cd079aa.png)

**步骤 6** - 复制上面屏幕截图中灰色下划线的 URL，然后在浏览器中打开该 URL。如果看到以下界面，说明 Laravel 已经安装成功。

![Laravel 已安装](img/0cefedeaba4bcd0767ff719931ce83af.png)