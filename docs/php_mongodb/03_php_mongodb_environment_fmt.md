# PHP 和 MongoDB - 环境设置

* * *

## 安装 MongoDB 数据库

[使用MongoDB - 环境设置](https://www.tutorialspoint.com/mongodb/mongodb_environment.htm)执行 MongoDB 安装步骤

## 安装PHP

使用 PHP 7 执行 PHP 安装步骤[- 环境设置](https://www.tutorialspoint.com/php7/php7_environment.htm)

## PHP MongoDB 驱动程序

要将 MongoDB 与 PHP 结合使用，您需要使用 MongoDB PHP 驱动程序。从 URL[下载 PHP 驱动程序](https://pecl.php.net/package/mongodb)下载驱动程序。请务必下载它的最新版本。现在解压缩存档并将 `php_mongo.dll` 放入 PHP 扩展目录（默认情况下为 `ext`），并将以下行添加到 `php.ini` 文件中 -

```
extension = php_mongo.dll
```

如果是 Windows，请确保 `libsasl.dll` 在 Windows 的 `PATH` 中。该 dll 可在 PHP 安装目录中找到。