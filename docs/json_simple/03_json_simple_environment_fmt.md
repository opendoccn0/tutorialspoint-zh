# JSON.simple - 环境设置

## 本地环境设置

JSON.simple 是一个 Java 库，因此第一个要求是在您的计算机上安装 JDK。

### 系统要求

| JDK | 记忆 | 磁盘空间 | 操作系统 |
| --- | --- | --- | --- |
| 1.5或以上。 | 没有最低要求。 | 没有最低要求。 | 没有最低要求。 |

### 第 1 步：验证计算机中的 Java 安装

首先，打开控制台并根据您正在使用的操作系统执行`java`命令。

| 操作系统 | 任务 | 命令 |
| --- | --- | --- |
| Windows | 打开命令控制台 | `c:\> java -version` |
| Linux | 打开命令终端 | `$ java -version` |
| 苹果 | 打开终端 | `machine:< joseph$ java -version` |

让我们验证所有操作系统的输出 -

| 操作系统 | 输出 |
| --- | --- |
| Windows | `java version "1.8.0_101" Java(TM) SE Runtime Environment (version 1.8.0_101)` |
| Linux | `java version "1.8.0_101" Java(TM) SE Runtime Environment (version 1.8.0_101)` |
| 苹果 | `java version "1.8.0_101" Java(TM) SE Runtime Environment (version 1.8.0_101)` |

如果您的系统上没有安装 Java，请从以下链接[www.oracle.com](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载 Java 软件开发工具包 (SDK)。我们假设 Java `1.8.0_101` 作为本教程的安装版本。

### 第二步：设置JAVA环境

设置`JAVA_HOME`环境变量以指向计算机上安装 Java 的基本目录位置。例如。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量`JAVA_HOME`为`C:\Program Files\Java\jdk1.8.0_101` |
| Linux | `export JAVA_HOME = /usr/local/java-current` |
| 苹果 | `export JAVA_HOME = /Library/Java/Home` |

将 Java 编译器位置附加到系统路径。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将字符串`C:\Program Files\Java\jdk1.8.0_101\bin`添加到系统变量`Path`的末尾。 |
| Linux | `export PATH = $PATH:$JAVA_HOME/bin/` |
| 苹果 | 不需要 |

如上所述，使用命令`java -version`验证 Java 安装。

### 第 3 步：下载 JSON.simple 存档

[从json-simple @ MVNRepository](https://mvnrepository.com/artifact/com.googlecode.json-simple/json-simple)下载最新版本的 JSON.simple jar 文件。在编写本教程时，我们已经下载了`json-simple-1.1.1.jar`，并将其复制到`C:\>JSON`文件夹中。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `json-simple-1.1.1.jar` |
| Linux | `json-simple-1.1.1.jar` |
| 苹果 | `json-simple-1.1.1.jar` |

### 第四步：设置JSON_JAVA环境

将`JSON_JAVA`环境变量设置为指向计算机上存储 JSON.simple jar 的基本目录位置。假设我们已将`json-simple-1.1.1.jar`存储在`JSON`文件夹中。

| 先生编号 | 操作系统和描述 |
| --- | --- |
| 1 | **Windows**将环境变量`JSON_JAVA`设置为`C:\JSON` |
| 2 | **Linux**`export JSON_JAVA = /usr/local/JSON` |
| 3 | **苹果**`export JSON_JAVA = /Library/JSON` |

### 第 5 步：设置 CLASSPATH 变量

将`CLASSPATH`环境变量设置为指向 JSON.simple jar 位置。

| 先生编号 | 操作系统和描述 |
| --- | --- |
| 1 | **Windows**设置环境变量`CLASSPATH`为`%CLASSPATH%;%JSON_JAVA%\json-simple-1.1.1.jar;.;` |
| 2 | **Linux**`export CLASSPATH = $CLASSPATH:$JSON_JAVA/json-simple-1.1.1.jar:.` |
| 3 | **苹果**`export CLASSPATH = $CLASSPATH:$JSON_JAVA/json-simple-1.1.1.jar:.` |