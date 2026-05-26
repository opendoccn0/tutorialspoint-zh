# Hibernate - 环境

本章介绍如何安装 Hibernate 和其他相关软件包来为 Hibernate 应用程序准备环境。我们将使用 MySQL 数据库来试验 Hibernate 示例，因此请确保您已经设置了 MySQL 数据库。有关 MySQL 的更多详细信息，您可以查看我们的[MySQL 教程](/mysql/index.htm)。

## 下载Hibernate

假设您的系统上已经安装了最新版本的 Java。以下是在您的系统上下载并安装 Hibernate 的简单步骤 -

*   选择是要在 Windows 还是 Unix 上安装 Hibernate，然后继续下一步，下载适用于 Windows 的 `.zip` 文件和适用于 Unix 的 `.tz` 文件。
*   从[http://www.hibernate.org/downloads](http://www.hibernate.org/downloads)下载最新版本的 Hibernate 。
*   在编写本教程时，我下载了`hibernate-distribution3.6.4.Final`，当您解压下载的文件时，它将为您提供如下图所示的目录结构

![Hibernate目录](img/b5e27249a76cb9d2638a3a39e1715fce.png)

## 安装Hibernate

下载并解压最新版本的 Hibernate 安装文件后，您需要执行以下两个简单步骤。确保正确设置 `CLASSPATH` 变量，否则在编译应用程序时将遇到问题。

*   现在，将`/lib`中的所有库文件复制到 `CLASSPATH` 中，并更改类路径变量以包含所有 JAR -
*   最后，将`hibernate3.jar`文件复制到 `CLASSPATH` 中。该文件位于安装的根目录中，是 Hibernate 完成其工作所需的主要 JAR。

## Hibernate先决条件

以下是 Hibernate 所需的包/库的列表，您应该在开始使用 Hibernate 之前安装它们。要安装这些软件包，您必须将库文件从`/lib`复制到 `CLASSPATH` 中，并相应地更改 `CLASSPATH` 变量。

| 序号 | 包/库 |
| :--- | :--- |
| 1 | `dom4j` XML 解析 [www.dom4j.org/](http://www.dom4j.org/) |
| 2 | `Xalan` XSLT 处理器 [https://xml.apache.org/xalan-j/](https://xml.apache.org/xalan-j/) |
| 3 | `Xerces` Xerces Java 解析器 [https://xml.apache.org/xerces-j/](https://xml.apache.org/xerces-j/) |
| 4 | `CGLIB` 在运行时对 Java 类进行适当的更改 [http://cglib.sourceforge.net/](http://cglib.sourceforge.net/) |
| 5 | `Log4j` 记录 Faremwork [https://logging.apache.org/log4j](https://logging.apache.org/log4j) |
| 6 | `Commons` 日志记录、电子邮件等 [https://jakarta.apache.org/commons](https://jakarta.apache.org/commons) |
| 7 | `SLF4J` Java 日志外观 [https://www.slf4j.org](https://www.slf4j.org/download.html) |