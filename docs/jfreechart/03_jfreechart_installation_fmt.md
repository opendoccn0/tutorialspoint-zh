# JFreeChart - 安装

JFreeChart 因其高效的图表创建和用户友好的安装设置而广受欢迎。本章介绍在 Windows 和 Linux 上设置 JFreeChart 的过程。安装 JFreeChart 时需要用户管理。

## 系统要求

| **JDK** | 1.5或以上 |
| **记忆** | 2GB内存 |
| **磁盘空间** | 无最低要求 |
| **操作系统版本** | Linux 或 Windows |

## 安装 JFreeChart

要安装 JFreeChart，有以下三个步骤：

![JFreeChart 步骤](img/ee0f17f3b3dd86b6feabd155f46fde80.png)

### 第 1 步：验证 Java 安装

要验证 Java 安装，请打开控制台并执行以下 `java` 命令：

| 操作系统 | 任务 | 命令 |
| Windows | 打开命令控制台 | `C:>java -版本` |
| Linux | 打开命令终端 | `$java-版本` |

正确完成 Java 安装后，您应该获得两个操作系统的以下输出：

| 序列号 | 操作系统和描述 |
| 1 | **Windows** `Java 版本“1.7.0_60”Java (TM) SE 运行时环境（版本 1.7.0_60-b19） Java HotSpot(TM) 64 位服务器 VM（版本 24.60-b09，混合模式）` |
| 2 | **Linux** `java 版本“1.7.0_25”OpenJDK 运行时环境 (rhel2.3.10.4.el6_4-x86_64) OpenJDK 64 位服务器 VM（内部版本 23.7-b01，混合模式）` |

如果您没有安装 Java，请从链接安装 Java 软件开发工具包 (SDK)：
[https://www.oracle.com/technetwork/java/javase/downloads/index.html](https://www.oracle.com/technetwork/java/javase/downloads/index.html)

我们假设您在继续本教程之前已经安装了 Java 1.7.0_60 版本。

### 第二步：设置JAVA环境

设置`JAVA_HOME`环境变量以指向计算机上安装 Java 的基本目录位置。例如：

| 序列号 | 操作系统和描述 |
| 1 | **Windows** 将环境变量 `JAVA_HOME` 设置为 `C:\ProgramFiles\java\jdk1.7.0_60` |
| 2 | **Linux** `export JAVA_HOME=/usr/local/java-current` |

将 Java 编译器位置附加到系统路径。

| 序列号 | 操作系统和描述 |
| 1 | **Windows** 追加字符串 `;C:\Program Files\Java\jdk1.7.0_60\bin` 到系统变量 `PATH` 的末尾。 |
| 2 | **Linux** `export PATH=$PATH:$JAVA_HOME/bin/` |

如上所述，根据提示的命令验证命令`java -version`。

### 第 3 步：安装 JFreeChart

从链接 [http://www.jfree.org/jfreechart/download/](http://www.jfree.org/jfreechart/download/) 下载最新版本的 `JFreeChart.zip`。将下载的文件解压缩到可以将所需库链接到 Java 程序的任何位置。下图显示了目录和文件的结构：

![自由图表](img/4e3415deba9661f771a94705540123eb.png)

将 `jfreechart-1.0.18.jar` 和 `jcommon-1.0.22.jar` 文件的完整路径添加到 `CLASSPATH` 中，如下所示：

| 序列号 | 操作系统和描述 |
| 1 | **Windows** 将字符串 `"C:\ jfreechart-1.0.18\lib\ jfreechart-1.0.18.jar"` 和 `"C:\ jfreechart-1.0.18\lib\ jcommon-1.0.22.jar"` 附加到用户的末尾变量类路径 |
| 2 | **Linux** `export CLASSPATH=$CLASSPATH: /usr/share/jfreechart1.0.18/lib/jfreechart-1.0.18.jar: /usr/share/jfreechart-1.0.18/lib/jcommon1.0.22.jar` |

**注意** - 为了与 MySql 数据库通信，您还需要将类路径设置为`mysql-connector-java-5.0.8-bin.jar`。