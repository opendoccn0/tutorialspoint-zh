# Java 泛型 - 环境设置

***

## 本地环境设置

JUnit 是 Java 的框架，因此第一个要求是在您的计算机上安装 JDK。

### 系统要求

| JDK | 1.5或以上。 |
| --- | --- |
| 记忆 | 没有最低要求。 |
| 磁盘空间 | 没有最低要求。 |
| 操作系统 | 没有最低要求。 |

## 第 1 步：验证计算机中的 Java 安装

首先，打开控制台并根据您正在使用的操作系统执行`java`命令。

| 操作系统 | 任务 | 命令 |
| --- | --- | --- |
| Windows | 打开命令控制台 | `c:\> java -version` |
| Linux | 打开命令终端 | `$ java -version` |
| 苹果 | 打开终端 | `机器：< joseph$ java -version` |

让我们验证所有操作系统的输出 -

| 操作系统 | 输出 |
| --- | --- |
| Windows | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| Linux | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| 苹果 | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM)64 位服务器 VM（内部版本 17.0-b17，混合模式，共享）` |

如果您的系统上没有安装 Java，请从以下链接下载 Java 软件开发工具包 (SDK)：[https://www.oracle.com](https://www.oracle.com/technetwork/java/javase/downloads/index.html)。我们假设 Java 1.6.0_21 作为本教程的安装版本。

## 第二步：设置JAVA环境

设置`JAVA_HOME`环境变量以指向计算机上安装 Java 的基本目录位置。例如。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量`JAVA_HOME`为`C:\Program Files\Java\jdk1.6.0_21` |
| Linux | `导出 JAVA_HOME = /usr/local/java-current` |
| 苹果 | `导出 JAVA_HOME = /Library/Java/Home` |

将 Java 编译器位置附加到系统路径。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将字符串`C:\Program Files\Java\jdk1.6.0_21\bin`添加到系统变量`Path`的末尾。 |
| Linux | `导出路径 = $PATH:$JAVA_HOME/bin/` |
| 苹果 | 不需要 |

如上所述，使用命令`java -version`验证 Java 安装。