# Spring WS - 环境设置

在本章中，我们将了解在基于 Windows 和 Linux 的系统上设置 Spring-WS 的过程。只需几个简单的步骤，Spring-WS 就可以轻松安装并与您当前的`Java环境`和`MAVEN`集成，无需任何复杂的设置过程。安装时需要用户管理。

## 系统要求

下表列出了系统要求，后续步骤将指导我们完成环境设置过程。

| JDK | Java SE 2 JDK 1.5 或更高版本 |
| 记忆 | 1 GB RAM（推荐） |
| 磁盘空间 | 无最低要求 |
| 操作系统版本 | Windows XP或以上、Linux |

现在让我们继续安装 Spring-WS 的步骤。

### 第 1 步：验证 Java 安装

首先，您需要在系统上安装 Java 软件开发工具包 (SDK)。要验证这一点，请根据您正在使用的平台执行以下两个命令中的任意一个。

如果 Java 安装已正确完成，那么它将显示 Java 安装的当前版本和规范。下表给出了示例输出。

| 平台 | 命令 | 样本输出 |
| Windows | 打开命令控制台并输入 ->java-版本 | Java版本“1.7.0_60”Java (TM) SE 运行时环境（内部版本 1.7.0_60-b19）Java Hotspot (TM) 64 位服务器 VM（内部版本 24.60-b09，混合模式） |
| Linux | 打开命令终端并输入 -$java-版本 | java版本“1.7.0_25”打开JDK运行环境（rhel-2.3.10.4.el6_4-x86_64）打开 JDK 64 位服务器 VM（内部版本 23.7-b01，混合模式） |

*   我们假设本教程的读者在其系统上安装了 Java SDK 版本 `1.7.0_60`。

*   如果您没有 Java SDK，请从[https://www.oracle.com/technetwork/java/javase/downloads/index.html](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载其当前版本并进行安装。

### 第 2 步：设置 Java 环境

将环境变量`JAVA_HOME`设置为指向计算机上安装 Java 的基本目录位置。

| 编号 | 平台及描述 |
| 1 | **Windows**将 `JAVA_HOME` 设置为 `C:\ProgramFiles\java\jdk1.7.0_60` |
| 2 | **Linux**导出 `JAVA_HOME=/usr/local/java-current` |

将 Java 编译器位置的完整路径附加到系统路径。

| 编号 | 平台及描述 |
| 1 | **Windows**将字符串“`C:\Program Files\Java\jdk1.7.0_60\bin`”附加到系统变量 `PATH` 的末尾。 |
| 2 | **Linux**导出 `PATH=$PATH:$JAVA_HOME/bin/` |

如上所述，从命令提示符处执行命令`java -version`。

### 第 3 步：下载 Maven 存档

从[https://maven.apache.org/download.cgi](https://maven.apache.org/download.cgi)下载 Maven 3.3.3

| 操作系统 | 档案名称 |
| Windows | `apache-maven-3.3.3-bin.zip` |
| Linux | `Apache-maven-3.3.3-bin.tar.gz` |
| 苹果 | `Apache-maven-3.3.3-bin.tar.gz` |

### 第 4 步：提取 Maven 存档

将存档解压到您想要安装 Maven 3.3.3 的目录。将从存档中创建子目录 `apache-maven-3.3.3`。

| 操作系统 | 位置（根据您的安装情况可能会有所不同） |
| Windows | `C:\Program Files\Apache Software Foundation\apache-maven-3.3.3` |
| Linux | `/usr/local/apache-maven` |
| 苹果 | `/usr/local/apache-maven` |

### 第5步：设置Maven环境变量

将 `M2_HOME`、`M2` 和 `MAVEN_OPTS` 添加到环境变量中。

| 操作系统 | 输出 |
| Windows | 使用系统属性设置环境变量。`M2_HOME=C:\Program Files\Apache Software Foundation\apache-maven-3.3.3``M2=%M2_HOME%\bin``MAVEN_OPTS=-Xms256m -Xmx512m` |
| Linux | 打开命令终端并设置环境变量。导出 `M2_HOME=/usr/local/apache-maven/apache-maven-3.3.3`导出`M2=$M2_HOME/bin`导出 `MAVEN_OPTS=-Xms256m -Xmx512m` |
| 苹果 | 打开命令终端并设置环境变量。导出 `M2_HOME=/usr/local/apache-maven/apache-maven-3.3.3`导出`M2=$M2_HOME/bin`导出 `MAVEN_OPTS=-Xms256m -Xmx512m` |

### 第6步：将Maven bin目录位置添加到系统路径

现在将 `M2` 变量附加到系统路径。

| 操作系统 | 输出 |
| Windows | 将字符串 `;%M2%` 附加到系统变量 `Path` 的末尾。 |
| Linux | 导出路径=`$M2:$PATH` |
| 苹果 | 导出路径=`$M2:$PATH` |

### 第 7 步：验证 Maven 安装

现在打开控制台，执行以下`mvn`命令。

| 操作系统 | 任务 | 命令 |
| Windows | 打开命令控制台 | `c:\> mvn --版本` |
| Linux | 打开命令终端 | `$ mvn --版本` |
| 苹果 | 打开终端 | 机器：< `joseph$ mvn --version` |

最后，验证上述命令的输出，应该如下所示 -

| 操作系统 | 输出 |
| Windows | Apache Maven 3.3.3 (7994120775791599e205a5524ec3e0dfe41d4a06;2015-04-22T17:27:37+05:30)Maven 主目录：`C:\Program Files\Apache Software Foundation\apache-maven-3.3.3`Java版本：1.7.0_75，供应商：Oracle CorporationJava 主目录：`C:\Program Files\Java\jdk1.7.0_75\jre`默认区域设置：en_US，平台编码：Cp1252 |
| Linux | Apache Maven 3.3.3 (7994120775791599e205a5524ec3e0dfe41d4a06;2015-04-22T17:27:37+05:30)Maven主页：`/usr/local/apache-maven/apache-maven-3.3.3`Java版本：1.7.0_75，供应商：Oracle CorporationJava主目录：`/usr/local/java-current/jdk1.7.0_75/jre` |
| 苹果 | Apache Maven 3.3.3 (7994120775791599e205a5524ec3e0dfe41d4a06;2015-04-22T17:27:37+05:30)Maven主页：`/usr/local/apache-maven/apache-maven-3.3.3`Java版本：1.7.0_75，供应商：Oracle CorporationJava主目录：`/Library/Java/Home/jdk1.7.0_75/jre` |

### 第 8 步：设置 Eclipse IDE

本教程中的所有示例都是使用 Eclipse IDE 编写的。建议读者在自己的计算机上安装最新版本的 Eclipse。要安装 Eclipse IDE，请从以下链接下载最新的 Eclipse 二进制文件[https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)。下载安装后，将二进制发行版解压到一个方便的位置。

例如，在Windows 上的`C:\eclipse`中，或在 Linux/Unix 上的`/usr/local/eclipse`中，最后适当地设置 `PATH` 变量。可以通过在 Windows 计算机上执行以下命令来启动 Eclipse，也可以直接双击 `eclipse.exe`。

```
%C:\eclipse\eclipse.exe
```

可以通过在 UNIX（Solaris、Linux 等）机器上执行以下命令来启动 Eclipse -

```
$/usr/local/eclipse/eclipse
```

成功启动后，如果一切正常，那么它应该显示以下屏幕 -

![Eclipse 主页](img/94d6b93e08bedcf1eecd2b42f2dcf948.png)

### 第 9 步：设置 Apache Tomcat

我们可以从[https://tomcat.apache.org/](https://tomcat.apache.org/)下载最新版本的 Tomcat。下载安装后，将二进制发行版解压到一个方便的位置。例如，在Windows 计算机上的`C:\apache-tomcat-7.0.59`中，或在 Linux/Unix 计算机上的`/usr/local/apache-tomcat-7.0.59`中，然后将`CATALINA_HOME`环境变量设置为指向安装地点。

Tomcat可以通过在windows机器上执行以下命令来启动，也可以直接双击 `startup.bat`

```
%CATALINA_HOME%\bin\startup.bat
或
C:\apache-tomcat-7.0.59\bin\startup.bat
```

Tomcat 可以通过在 UNIX（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$CATALINA_HOME/bin/startup.sh
或
/usr/local/apache-tomcat-7.0.59/bin/startup.sh
```

成功启动后，可以通过访问`http://localhost:8080/`来使用 Tomcat 附带的默认 Web 应用程序。如果一切正常，那么它应该显示以下屏幕 -

![雄猫](img/422cf712768c6bbd07a650d1646b5913.png)

有关配置和运行 Tomcat 的更多信息可以在此处包含的文档以及 Tomcat 网站上找到 - [https://tomcat.apache.org](https://tomcat.apache.org)

可以通过在 Windows 计算机上执行以下命令来停止 Tomcat -

```
%CATALINA_HOME%\bin\shutdown
或
C:\apache-tomcat-7.0.59\bin\shutdown
```

可以通过在 UNIX（Solaris、Linux 等）机器上执行以下命令来停止 Tomcat -

```
$CATALINA_HOME/bin/shutdown.sh
或
/usr/local/apache-tomcat-7.0.59/bin/shutdown.sh
```

完成最后一步后，我们就准备好继续第一个 Web 服务示例，我们将在下一章中讨论该示例。