# EasyMock - 环境设置

本章将带您完成在基于 Windows 和 Linux 的系统上设置 EasyMock 的过程。EasyMock 可以轻松安装并与您当前的 Java 环境集成，只需几个简单的步骤，无需任何复杂的设置过程。安装时需要用户管理。

## 系统要求

| JDK | Java SE 2 JDK 1.5 或更高版本 |
| --- | --- |
| 记忆 | 1 GB RAM（推荐） |
| 磁盘空间 | 无最低要求 |
| 操作系统版本 | Windows XP或以上、Linux |

现在让我们继续安装 EasyMock 的步骤。

### 第 1 步：验证您的 Java 安装

首先，您需要在系统上安装 Java 软件开发工具包 (SDK)。要验证这一点，请根据您正在使用的平台执行这两个命令中的任意一个。

如果 Java 安装已正确完成，那么它将显示 Java 安装的当前版本和规范。下表给出了示例输出。

| 平台 | 命令 | 样本输出 |
| --- | --- | --- |
| Windows | 打开命令控制台并输入：`>java –版本` | java 版本“11.0.11”2021-04-20 LTSJava(TM) SE 运行时环境 18.9（内部版本 11.0.11+9-LTS-194）Java HotSpot(TM) 64 位服务器 VM 18.9（内部版本 11.0.11+9-LTS-194，混合模式） |
| Linux | 打开命令终端并输入：`$java –版本` | java 版本“11.0.11”2021-04-20 LTS打开JDK运行时环境18.9（内部版本11.0.11+9-LTS-194）打开JDK 64位服务器VM（内部版本11.0.11+9-LTS-194，混合模式） |

*   我们假设本教程的读者已在其系统上安装了 Java SDK 版本 11.0.11。
*   如果您没有 Java SDK，请从[https://www.oracle.com/technetwork/java/javase/downloads/index.html](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载其当前版本并进行安装。

### 第 2 步：设置 Java 环境

将环境变量 `JAVA_HOME` 设置为指向计算机上安装 Java 的基本目录位置。例如，

| 序号 | 平台及描述 |
| --- | --- |
| 1 | **Windows**将 `JAVA_HOME` 设置为 `C:\ProgramFiles\java\jdk11.0.11` |
| 2 | **Linux**`export JAVA_HOME = /usr/local/java-current` |

将 Java 编译器位置的完整路径附加到系统路径。

| 序号 | 平台及描述 |
| --- | --- |
| 1 | **Windows**将字符串“`C:\Program Files\Java\jdk11.0.11\bin`”附加到系统变量 `PATH` 的末尾。 |
| 2 | **Linux**`export PATH=$PATH:$JAVA_HOME/bin/` |

如上所述，从命令提示符处执行命令 `java -version`。

### 第三步：安装EasyMock库

从[https://easymock.org/](https://easymock.org/)下载最新版本的 EasyMock，并将其内容解压缩到一个文件夹，从该文件夹中可以将所需的库链接到您的 Java 程序。让我们假设这些文件收集在 C 驱动器上的文件夹中。

将所需 jar 的完整路径添加到 `CLASSPATH` 中，如下所示。

| 序号 | 平台及描述 |
| --- | --- |
| 1 | **Windows**将以下字符串附加到用户变量的末尾 `CLASSPATH` -`C:\easymock\easymock-4.3.jar;` |
| 2 | **Linux**`export CLASSPATH = $CLASSPATH：/usr/share/easymock\easymock-4.3.tar：` |

### 第 4 步：下载 JUnit 存档

从[Github](https://github.com/junit-team/junit/wiki/Download-and-Install)下载最新版本的 JUnit jar 文件。将文件夹保存在位置 `C:\>Junit`。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `junit4.13.2.jar`、`hamcrest-core-1.3.jar` |
| Linux | `junit4.13.2.jar`、`hamcrest-core-1.3.jar` |

### 第5步：设置JUnit环境

将 `JUNIT_HOME` 环境变量设置为指向计算机上存储 JUnit jar 的基本目录位置。下表显示了如何在不同操作系统上设置此环境变量，假设我们已将 `junit4.13.2.jar` 和 `hamcrest-core-1.3.jar` 存储在 `C:\>Junit` 中。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量 `JUNIT_HOME` 设置为 `C:\JUNIT` |
| Linux | `export JUNIT_HOME=/usr/local/JUNIT` |

### 第 6 步：设置 CLASSPATH 变量

将 `CLASSPATH` 环境变量设置为指向 JUnit jar 位置。下表显示了它在不同操作系统上的完成方式。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量`CLASSPATH`为`%CLASSPATH%;%JUNIT_HOME%\junit4.13.2.jar;%JUNIT_HOME%\hamcrest-core-1.3.jar;`。 |
| Linux | `export CLASSPATH=$CLASSPATH:$JUNIT_HOME/junit4.13.2.jar:$JUNIT_HOME/hamcrest-core-1.3.jar:`。 |