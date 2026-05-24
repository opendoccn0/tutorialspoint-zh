# Laravel - 转储服务器

* * *

Laravel 转储服务器随 Laravel 5.7 版本一起提供。以前的版本不包括任何转储服务器。转储服务器将成为 laravel/laravel Composer 文件中的开发依赖项。

随着版本 5.7 的发布，您将获得此命令，其中包含一个开箱即用的概念，允许用户将数据转储到控制台或 HTML 文件而不是浏览器。命令执行如下 -

```
php artisan dump-server
# Or send the output to an HTML file
php artisan dump-server --format=html > dump.html

```

## 解释

该命令在后台运行一个服务器，该服务器有助于收集从应用程序发送的数据，并通过控制台发送输出。当命令不在前台运行时， dump() 函数默认会工作。