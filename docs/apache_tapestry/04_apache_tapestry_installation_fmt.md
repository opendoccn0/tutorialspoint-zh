# Apache Tapestry - 安装

在本章中，我们将讨论如何在我们的计算机上安装 Tapestry。

## 先决条件

Tapestry 的唯一依赖项是 `Core Java`。Tapestry是独立开发的，没有使用任何第三方库/框架。甚至 Tapestry 使用的 IoC 库也是从头开始开发的。用 Tapestry 编写的 Web 应用程序可以从控制台本身构建和部署。

我们可以使用 `Maven`、`Eclipse` 和 `Jetty` 来改善开发体验。`Maven` 提供快速启动应用程序模板和选项，以在 `Jetty`（Java 事实上的开发服务器）中托管应用程序。`Eclipse` 提供了广泛的项目管理功能，并与 `Maven` 很好地集成。

理想的挂毯应用程序开发需要以下内容 -
*   Java 1.6 或更高版本
*   阿帕奇 `Maven`
*   `Eclipse` 集成开发环境
*   `Jetty` 服务器

## 验证 Maven 安装

希望您已经在计算机上安装了 `Maven`。要验证 `Maven` 安装，请输入以下命令 -
```
mvn --version
```
您可以看到如下所示的响应 -
```
Apache Maven 3.3.9 (bb52d8502b132ec0a5a3f4c09453c07478323dc5; 2015-1110T22:11:47+05:30) 
Maven home: /Users/workspace/maven/apache-maven-3.3.9 
Java version: 1.8.0_92, vendor: Oracle Corporation 
Java home: /Library/Java/JavaVirtualMachines/jdk1.8.0_92.jdk/Contents/Home/jre 
Default locale: en_US, platform encoding: UTF-8 
OS name: "mac os x", version: "10.11.4", arch: "x86_64", family: "mac"
```
如果尚未安装 `Maven`，请访问 [`Maven`](https://maven.apache.org/) 网站下载并安装最新版本的 `Maven`。

## 下载挂毯

Tapestry的最新版本是5.4，可以从 [`Tapestry`](https://tapestry.apache.org/) 网站下载。下载[二进制](https://www.apache.org/dyn/closer.cgi/tapestry/apache-tapestry-5.4.0-bin.zip)包就足够了。如果我们使用 `Maven` 快速启动模板，那么就没有必要单独下载 `Tapestry`。`Maven` 会自动下载必要的 `Tapestry` Jars 并配置应用程序。我们将在下一章讨论如何使用 `Maven` 创建基本的 `Tapestry` 应用程序。