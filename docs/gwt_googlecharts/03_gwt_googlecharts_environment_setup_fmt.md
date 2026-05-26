# GWT Google Charts - 环境设置

本教程将指导您如何准备开发环境以开始使用 Google Charts 和 GWT Framework。本教程还将教您如何在安装 GWT Framework 之前在计算机上安装 `JDK`、`Tomcat` 和 `Eclipse`。

## 系统要求

`GWT` 需要 `JDK` 1.6 或更高版本，因此第一个要求是在您的计算机中安装 `JDK`。

| 项目 | 要求 |
| :--- | :--- |
| JDK | 1.6或以上。 |
| 记忆 | 没有最低要求。 |
| 磁盘空间 | 没有最低要求。 |
| 操作系统 | 没有最低要求。 |

按照给定的步骤设置您的环境，以开始 `GWT` 应用程序开发。

## 第 1 步 - 验证计算机上的 Java 安装

现在打开控制台并执行以下 `java` 命令。

| 操作系统 | 任务 | 命令 |
| :--- | :--- | :--- |
| Windows | 打开命令控制台 | `c:\> java -version` |
| Linux | 打开命令终端 | `$ java -version` |
| 苹果 | 打开终端 | `machine:~ Joseph$ java -version` |

让我们验证所有操作系统的输出。

| 序号 | 操作系统和生成的输出 |
| :--- | :--- |
| 1 | **Windows**<br>`java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (version 1.6.0_21-b07)`<br>`Java HotSpot(TM) Client VM (build 17.0-b17, mixed mode, shared)` |
| 2 | **Linux**<br>`java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (version 1.6.0_21-b07)`<br>`Java HotSpot(TM) Client VM (build 17.0-b17, mixed mode, shared)` |
| 3 | **苹果**<br>`java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (version 1.6.0_21-b07)`<br>`Java HotSpot(TM) 64-Bit Server VM (build 17.0-b17, mixed mode, shared)` |

## 第 2 步 - 设置 Java 开发工具包 (JDK)

如果您尚未安装 Java，则可以从 Oracle 的 Java 站点安装 Java 软件开发工具包 (`SDK`)：[Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)。您将在下载的文件中找到安装 `JDK` 的说明，按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

设置 `JAVA_HOME` 环境变量以指向计算机上安装 Java 的基本目录位置。例如：

| 序号 | 操作系统和输出 |
| :--- | :--- |
| 1 | **Windows**<br>设置环境变量 `JAVA_HOME` 为 `C:\Program Files\Java\jdk1.6.0_21` |
| 2 | **Linux**<br>`export JAVA_HOME=/usr/local/java-current` |
| 3 | **苹果**<br>`export JAVA_HOME=/Library/Java/Home` |

将 Java 编译器位置附加到系统路径。

| 序号 | 操作系统和输出 |
| :--- | :--- |
| 1 | **Windows**<br>将字符串 `;%JAVA_HOME%\bin` 附加到系统变量 `Path` 的末尾。 |
| 2 | **Linux**<br>`export PATH=$PATH:$JAVA_HOME/bin/` |
| 3 | **苹果**<br>不需要 |

或者，如果您使用集成开发环境 (`IDE`)，例如 `Borland JBuilder`、`Eclipse`、`IntelliJ IDEA` 或 `Sun ONE Studio`，请编译并运行一个简单的程序以确认 `IDE` 知道您安装 Java 的位置，否则按照给定文档进行正确设置 `IDE` 的。

## 第 3 步 - 设置 Eclipse IDE

本教程中的所有示例都是使用 `Eclipse IDE` 编写的。所以我建议你应该根据你的操作系统在你的机器上安装最新版本的 `Eclipse`。

要安装 `Eclipse IDE`，请从 [https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/) 下载最新的 `Eclipse` 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 `C:\eclipse` 中，或在 Linux/Unix 上的 `/usr/local/eclipse` 中，最后适当地设置 `PATH` 变量。

可以通过在 Windows 机器上执行以下命令来启动 `Eclipse`，也可以直接双击 `eclipse.exe`。

```
C:\eclipse\eclipse.exe
```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 `Eclipse`。

```
/usr/local/eclipse/eclipse
```

成功启动后，如果一切正常，那么它应该显示结果。

## 第 4 步：安装适用于 Eclipse 的 GWT SDK 和插件

按照链接 [Plugin for Eclipse（包括 SDK）](https://developers.google.com/web-toolkit/download) 中给出的说明安装 `GWT SDK` 和 `Plugin for Eclipse` 版本（已安装在您的计算机上）。

成功设置 `GWT` 插件后，如果一切正常，那么它应该显示以下屏幕，其中 **Google 图标** 标有红色矩形。

## 第 5 步：安装 Google 图表

从 [MVN Repository](https://mvnrepository.com/artifact/com.googlecode.gwt-charts/gwt-charts/) 页面下载最新的 `Google Charts` jar 并将其添加到项目的类路径中。

在 `<project-name>.gwt.xml` 文件中添加以下条目。

```xml
<inherits name = "com.googlecode.gwt.charts.Charts"/>
```