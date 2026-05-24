# Zend 框架 - 安装

* * *

要安装 Zend Framework，我们必须首先安装 Composer 和最新版本的 PHP，如以下步骤所示。

*   **安装 Composer** - Zend 使用 Composer 来管理其依赖项，因此请确保您的计算机上安装了 Composer。如果没有安装Composer，则访问[Composer](https://getcomposer.org/download/)官网并安装。

*   **安装最新版本的 PHP** - 要获得 Zend Framework 的最大优势，请安装最新版本的 PHP。Zend Framework 3 所需的最低版本是 PHP 5.6 或更高版本。

## 安装 Zend 框架

Zend Framework 可以通过两种方式安装。它们如下 -

*   手动安装
*   基于 Composer 的安装

让我们详细讨论这两种安装。

### 手动安装

通过访问以下链接下载最新版本的 Zend Framework – [https://framework.zend.com/downloads/archives](https://framework.zend.com/downloads/archives)

将下载的存档文件的内容提取到您想要保留的文件夹中。一旦您的本地计算机上有了可用的 Zend Framework 副本，基于 Zend Framework 的 Web 应用程序就可以访问框架类。尽管有多种方法可以实现此目的，但您的 PHP **include_path**需要包含发行版中 /library 目录下 Zend Framework 类的路径。此方法仅适用于 Zend Framework 2.4 版及更早版本。

### 基于 Composer 的安装

要轻松安装 Zend Framework，请使用 Composer 工具。这是安装最新版本 Zend Framework 的首选方法。要安装 Zend Framework 的所有组件，请使用以下 Composer 命令 -

```
$ composer require zendframework/zendframework

```

每个 Zend Framework 模块/组件也可以单独安装。例如，要安装Zend Framework 的**MVC 组件**，请使用以下**Composer**命令 -

```
$ composer require zendframework/zend-mvc

```