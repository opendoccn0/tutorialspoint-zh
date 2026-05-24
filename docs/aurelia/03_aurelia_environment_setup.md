# Aurelia - 环境设置

* * *

在本章中，您将学习如何开始使用 Aurelia 框架。在此之前，您需要在系统上安装**NodeJS 。**

| 先生编号 | 软件及说明 |
| 1 | **NodeJS 和 NPM**NodeJS 是 Aurelia 开发所需的平台。查看我们的[NodeJS 环境设置](/nodejs/nodejs_environment_setup.htm)。 |

## 第 1 步 - 下载 Aurelia 软件包

在下载 Aurelia 包之前，让我们在桌面上创建一个文件夹，用于放置我们的应用程序。

```
C:\Users\username\Desktop>mkdir aureliaApp

```

[现在我们可以从Aurelia](https://aurelia.io/docs/build-systems/aurelia-cli/)官方网站下载该软件包。

Aurelia 支持**ES2016**和**TypeScript**。我们将使用**ES2016**。将下载的文件解压到我们上面创建的**aureliaApp文件夹中。**

## 第 2 步 - 安装 Web 服务器

**首先，我们需要从命令提示符**窗口安装 Web 服务器。

```
C:\Users\username\Desktop\aureliaApp>npm install http-server -g

```

## 第 3 步 - 启动 Web 服务器

**要启动 Web 服务器，我们需要在命令提示符**下运行以下代码。

```
C:\Users\username\Desktop\aureliaApp>http-server -o -c-1

```

我们可以在浏览器中看到我们的第一个 Aurelia 应用程序。

![Aurelia 环境设置开始](img/3f533bd9fd5ff48d5ad833bb9cd3e34e.png)