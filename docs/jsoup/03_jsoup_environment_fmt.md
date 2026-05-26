# jsoup - 环境设置

## 第 1 步：验证计算机中的 Java 安装

首先，打开控制台并根据您正在使用的操作系统执行 `java` 命令。

| 操作系统 | 任务 | 命令 |
| :--- | :--- | :--- |
| Windows | 打开命令控制台 | `c:\> java -版本` |
| Linux | 打开命令终端 | `$ java -版本` |
| 苹果 | 打开终端 | `机器：< joseph$ java -版本` |

让我们验证所有操作系统的输出：

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | Java 11.0.11 2021-04-20 LTS<br>Java(TM) SE 运行时环境 18.9（内部版本 11.0.11+9-LTS-194）<br>Java HotSpot(TM) 64 位服务器 VM 18.9（内部版本 11.0.11+9-LTS-194，混合模式） |
| Linux | Java 11.0.11 2021-04-20 LTS<br>Java(TM) SE 运行时环境 18.9（内部版本 11.0.11+9-LTS-194）<br>Java HotSpot(TM) 64 位服务器 VM 18.9（内部版本 11.0.11+9-LTS-194，混合模式） |
| 苹果 | Java 11.0.11 2021-04-20 LTS<br>Java(TM) SE 运行时环境 18.9（内部版本 11.0.11+9-LTS-194）<br>Java HotSpot(TM) 64 位服务器 VM 18.9（内部版本 11.0.11+9-LTS-194，混合模式） |

如果您的系统上没有安装 Java，请从以下链接下载 Java 软件开发工具包 (SDK)：[www.oracle.com/technetwork/java/javase/downloads/index.html](http://www.oracle.com/technetwork/java/javase/downloads/index.html)。我们假设 Java 11.0.11 作为本教程的安装版本。

## 第二步：设置 JAVA 环境

设置 `JAVA_HOME` 环境变量以指向计算机上安装 Java 的基本目录位置。例如：

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | 设置环境变量 `JAVA_HOME` 为 `C:\Program Files\Java\jdk11.0.11` |
| Linux | `导出 JAVA_HOME = /usr/local/java-current` |
| 苹果 | `导出 JAVA_HOME = /Library/Java/Home` |

将 Java 编译器位置附加到系统路径。

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | 将字符串 `C:\Program Files\Java\jdk11.0.11\bin` 添加到系统变量 `Path` 的末尾。 |
| Linux | `导出路径 = $PATH:$JAVA_HOME/bin/` |
| 苹果 | 不需要 |

如上所述，使用命令 `java -version` 验证 Java 安装。

## 第 3 步：下载 jsoup 存档

[从 Maven Repository](https://mvnrepository.com/artifact/org.jsoup/jsoup/1.14.3) 下载最新版本的 jsoup jar 文件。在编写本教程时，我们已经下载了 `jsoup-1.14.3.jar` 并将其复制到 `C:\>jsoup` 文件夹中。

| 操作系统 | 档案名称 |
| :--- | :--- |
| Windows | `jsoup-1.14.3.jar` |
| Linux | `jsoup-1.14.3.jar` |
| 苹果 | `jsoup-1.14.3.jar` |

## 第四步：设置 jsoup 环境

设置 `JSOUP_HOME` 环境变量以指向计算机上存储 jsoup jar 的基本目录位置。假设我们已将 `jsoup-1.14.3.jar` 存储在 `JSOUP` 文件夹中。

| 先生编号 | 操作系统和描述 |
| :--- | :--- |
| 1 | **Windows** 将环境变量 `JSOUP_HOME` 设置为 `C:\JSOUP` |
| 2 | **Linux** `导出 JSOUP_HOME = /usr/local/JSOUP` |
| 3 | **苹果** `导出 JSOUP_HOME = /Library/JSOUP` |

## 第 5 步：设置 CLASSPATH 变量

设置 `CLASSPATH` 环境变量以指向 JSOUP jar 位置。

| 先生编号 | 操作系统和描述 |
| :--- | :--- |
| 1 | **Windows** 设置环境变量 `CLASSPATH` 为 `%CLASSPATH%;%JSOUP_HOME%\jsoup-1.14.3.jar;.;` |
| 2 | **Linux** `导出 CLASSPATH = $CLASSPATH:$JSOUP_HOME/jsoup-1.14.3.jar:.` |
| 3 | **苹果** `导出 CLASSPATH = $CLASSPATH:$JSOUP_HOME/jsoup-1.14.3.jar:.` |