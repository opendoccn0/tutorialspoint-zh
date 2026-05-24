# JDB - 安装

* * *

本章介绍如何在基于 Windows 和 Linux 的系统上安装 JDB。JDB 是 JDK 的一部分。因此，安装 JDK 足以在命令提示符下使用 JDB。

## 系统要求

以下是安装 JDB 的系统要求：

| JDK | Java SE 2 JDK 1.5 或更高版本 |
| 记忆 | 1 GB RAM（推荐） |
| 磁盘空间 | 无最低要求 |
| 操作系统版本 | Windows XP或以上、Linux |

请按照下面给出的简单步骤在您的系统上安装 JDB。

## 第 1 步：验证 Java 安装

首先，您需要在系统上安装 Java 软件开发工具包 (SDK)。要验证这一点，请根据您正在使用的平台执行这两个命令中的任意一个。

如果 Java 安装已正确完成，则会显示 Java 安装的当前版本和规格。下表给出了示例输出。

| 平台 | 命令 | 样本输出 |
| Windows | 打开命令控制台并输入：**\>java –版本** | Java版本“1.7.0_60”Java (TM) SE 运行时环境（内部版本 1.7.0_60-b19）Java Hotspot (TM) 64 位服务器 VM（内部版本 24.60-b09，混合模式） |
| Linux | 打开命令终端并输入：**$java –版本** | java版本“1.7.0_25”打开JDK运行环境（rhel-2.3.10.4.el6_4-x86_64）打开 JDK 64 位服务器 VM（内部版本 23.7-b01，混合模式） |

我们假设本教程的读者在其系统上安装了 Java SDK 版本 1.7.0_60。如果您没有 Java SDK，请从链接[http://www.oracle.com/technetwork/java/javase/downloads/index.html](http://www.oracle.com/technetwork/java/javase/downloads/index.html)下载其当前版本并安装。

## 第2步：设置Java环境

将环境变量 JAVA_HOME 设置为指向计算机上安装 Java 的基本目录位置。例如，

| 平台 | 描述 |
| Windows | 将 JAVA_HOME 设置为 C:\ProgramFiles\java\jdk1.7.0_60 |
| Linux | 导出 JAVA_HOME=/usr/local/java |

将 Java 编译器位置的完整路径附加到系统路径。

| 平台 | 描述 |
| Windows | 在系统变量 PATH 的末尾附加字符串“C:\Program Files\Java\jdk1.7.0_60\bin”。 |
| Linux | 导出路径=$PATH:$JAVA_HOME/bin/ |

如上所述，从命令提示符处执行命令**java -version 。**

## 步骤 3：验证 JDB 安装

验证JDB版本如下：

| 平台 | 命令 | 样本输出 |
| Windows | 打开命令控制台并输入：**\>jdb –版本** | 这是 JDB 版本 1.6（Java SE 版本 1.7.0_60） |
| Linux | 打开命令终端并输入：**$jdb –版本** | 这是 JDB 版本 1.6（Java SE 版本 1.7.0_60） |