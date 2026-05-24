# Laravel - 配置

* * *

在上一章中，我们已经看到Laravel的基本配置文件都包含在**config**目录中。在本章中，我们将讨论配置中包含的类别。

## 环境配置

环境变量是为您的 Web 应用程序提供 Web 服务列表的变量。所有环境变量都在**.env**文件中声明，其中包括初始化配置所需的参数。

默认情况下，**.env**文件包含以下参数 -

```
APP_ENV = local
APP_DEBUG = true
APP_KEY = base64:ZPt2wmKE/X4eEhrzJU6XX4R93rCwYG8E2f8QUA7kGK8 =
APP_URL = http://localhost
DB_CONNECTION = mysql
DB_HOST = 127.0.0.1
DB_PORT = 3306
DB_DATABASE = homestead
DB_USERNAME = homestead
DB_PASSWORD = secret
CACHE_DRIVER = file
SESSION_DRIVER = file
QUEUE_DRIVER = sync
REDIS_HOST = 127.0.0.1
REDIS_PASSWORD = null
REDIS_PORT = 6379
MAIL_DRIVER = smtp
MAIL_HOST = mailtrap.ioMAIL_PORT = 2525
MAIL_USERNAME = null
MAIL_PASSWORD = null
MAIL_ENCRYPTION = null

```

### 要点

在使用 Laravel 的基本配置文件时，需要注意以下几点 -

*   **.env**文件不应提交给应用程序源代码管理，因为每个开发人员或用户都有一些针对 Web 应用程序的预定义环境配置。

*   对于备份选项，开发团队应包含**.env.example**文件，该文件应包含默认配置。

### 检索环境变量

**.env**文件中声明的所有环境变量都可以通过**env-helper**函数访问，该函数将调用相应的参数。每当应用程序收到来自用户端的请求时，这些变量也会列出到**$_ENV全局变量中。**您可以访问环境变量，如下所示 -

```
'env' => env('APP_ENV', 'production'),

```

**env-helper函数在****config**文件夹中包含的**app.php**文件中调用。上面给出的示例是调用基本本地参数。

 **## 访问配置值

您可以使用全局配置帮助器功能轻松访问应用程序中任何位置的配置值。如果配置值未初始化，则返回默认值。

例如，要设置默认时区，请使用以下代码 -

```
config(['app.timezone' => 'Asia/Kolkata']);

```

## 配置缓存

为了提高性能并增强 Web 应用程序，缓存所有配置值非常重要。缓存配置值的命令是 -

```
config:cache

```

以下屏幕截图显示了系统方法中的缓存 -

![配置缓存](img/3c0279005ccaa59fd6aad255738a8450.png)

## 维护模式

有时您可能需要更新某些配置值或在网站上执行维护。在这种情况下，将其保持在**维护模式**会让您更轻松。此类保持在维护模式的 Web 应用程序会抛出异常，即**MaintenanceModeException**，状态代码为 503。

您可以使用以下命令在 Laravel Web 应用程序上启用维护模式 -

```
php artisan down

```

![PHP Artisian 羽绒服](img/e92155fb0773ae28dff7ab418c6d8914.png)

以下屏幕截图显示了 Web 应用程序关闭时的外观 -

![启动维护模式](img/2387272f1c551332dc5d0e12f68f8aca.png)

完成更新和其他维护工作后，您可以使用以下命令禁用 Web 应用程序上的维护模式 -

```
php artisan up

```

![开始维护](img/2c3bbcbc1cf8221c86410e921f6de2ac.png)

现在，您可以发现该网站显示了功能正常的输出，并描述了维护模式现已删除，如下所示 -

![Laravel 已安装](img/0cefedeaba4bcd0767ff719931ce83af.png)**