# JSF - 环境设置

本章将指导您如何准备开发环境以开始使用 JSF Framework。在设置 JSF Framework 之前，您将了解如何在计算机上设置 `JDK`、`Eclipse`、`Maven` 和 `Tomcat`。

## 系统要求

`JSF` 需要 `JDK` 1.5 或更高版本，因此第一个要求是在您的计算机上安装 `JDK`。

| **JDK** | 1.5或以上 |
| :--- | :--- |
| **记忆** | 无最低要求 |
| **磁盘空间** | 无最低要求 |
| **操作系统** | 无最低要求 |

## JSF 应用程序开发的环境设置

按照给定的步骤设置您的环境，以开始 `JSF` 应用程序开发。

### 第 1 步：验证计算机上的 Java 安装

打开控制台并执行以下 `Java` 命令。

| 操作系统 | 任务 | 命令 |
| :--- | :--- | :--- |
| Windows | 打开命令控制台 | `c:\> java -版本` |
| Linux | 打开命令终端 | `$ java -版本` |
| 苹果 | 打开终端 | `机器：~ Joseph$ java -版本` |

让我们验证所有操作系统的输出 -

| 操作系统 | 生成的输出 |
| :--- | :--- |
| Windows | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| Linux | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| 苹果 | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM)64 位服务器 VM（内部版本 17.0-b17，混合模式，共享）` |

### 第 2 步：设置 Java 开发工具包 (JDK)

如果您没有安装 `Java`，那么您可以从 `Oracle` 的 `Java` 站点 - [Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)安装 `Java` 软件开发工具包 (`SDK`) 。您将在下载的文件中找到安装 `JDK` 的说明，按照给定的说明进行安装和配置设置。最后，设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

设置 `JAVA_HOME` 环境变量以指向计算机上安装 `Java` 的基本目录位置。

例如 -

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | 设置环境变量`JAVA_HOME`为`C:\Program Files\Java\jdk1.6.0_21` |
| Linux | `export JAVA_HOME=/usr/local/java-current` |
| 苹果 | `export JAVA_HOME=/Library/Java/Home` |

将 `Java` 编译器位置附加到系统路径。

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | 将字符串 `;%JAVA_HOME%\bin` 附加到系统变量 `Path` 的末尾。 |
| Linux | `export PATH=$PATH:$JAVA_HOME/bin/` |
| 苹果 | 不需要 |

或者，如果您使用 `Borland JBuilder`、`Eclipse`、`IntelliJ IDEA` 或 `Sun ONE Studio` 等集成开发环境 (`IDE`)，请编译并运行一个简单的程序以确认 `IDE` 知道您安装 `Java` 的位置。否则，请根据`IDE`的给定文档进行正确的设置。

### 第 3 步：设置 Eclipse IDE

本教程中的所有示例都是使用 `Eclipse IDE` 编写的。因此，我们建议您根据您的操作系统在计算机上安装最新版本的 `Eclipse`。

要安装 `Eclipse IDE`，请从 [https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/) 下载带有 `WTP` 支持的最新 `Eclipse` 二进制文件。下载安装文件后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 `C:\eclipse` 中，或在 Linux/Unix 上的 `/usr/local/eclipse` 中，最后适当设置 `PATH` 变量。

在 Windows 机器上可以通过执行以下命令来启动 `Eclipse`，或者您可以直接双击 `eclipse.exe`

```
%C:\eclipse\eclipse.exe
```

在 Unix（Solaris、Linux 等）机器上可以通过执行以下命令来启动 `Eclipse` −

```
$/usr/local/eclipse/eclipse
```

成功启动后，如果一切正常，它将显示以下结果。

![Eclipse 主页](img/830f35c93bb405fc726ea5c8601a0e54.png)

***注意** − 使用以下 `Eclipse` 软件更新站点将 `m2eclipse` 插件安装到 `eclipse`

`m2eclipse` 插件 - [https://m2eclipse.sonatype.org/update/](https://www.eclipse.org/m2e/)。

此插件使开发人员能够在 `eclipse` 中使用嵌入式/外部 `maven` 安装来运行 `maven` 命令。

### 第 4 步：下载 Maven 存档文件

从 [https://maven.apache.org/download.html](https://maven.apache.org/download.html) 下载 `Maven 2.2.1`

| OS | Archive name |
| :--- | :--- |
| Windows | `apache-maven-2.0.11-bin.zip` |
| Linux | `apache-maven-2.0.11-bin.tar.gz` |
| Mac | `apache-maven-2.0.11-bin.tar.gz` |

### 第 5 步：解压 Maven 存档文件

将存档文件解压到您希望安装 `Maven 2.2.1` 的目录。将从存档文件中创建子目录 `apache-maven-2.2.1`。

| OS | Location (can be different based on your installation) |
| :--- | :--- |
| Windows | `C:\Program Files\Apache Software Foundation\apache-maven-2.2.1` |
| Linux | `/usr/local/apache-maven` |
| Mac | `/usr/local/apache-maven` |

### 第 6 步：设置 Maven 环境变量

将 `M2_HOME`、`M2`、`MAVEN_OPTS` 添加到环境变量。

| OS | Output |
| :--- | :--- |
| Windows | 使用系统属性设置环境变量。`M2_HOME=C:\Program Files\Apache Software Foundation\apachemaven-2.2.1` `M2=%M2_HOME%\bin` `MAVEN_OPTS=-Xms256m -Xmx512m` |
| Linux | 打开命令终端并设置环境变量。`export M2_HOME=/usr/local/apache-maven/apache-maven-2.2.1` `export M2=%M2_HOME%\bin` `export MAVEN_OPTS=-Xms256m -Xmx512m` |
| Mac | 打开命令终端并设置环境变量。`export M2_HOME=/usr/local/apache-maven/apache-maven-2.2.1` `export M2=%M2_HOME%\bin` `export MAVEN_OPTS=-Xms256m -Xmx512m` |

### 第 7 步：将 Maven bin 目录位置添加到系统路径

现在将 `M2` 变量附加到系统路径。

| OS | Output |
| :--- | :--- |
| Windows | 将字符串 `;%M2%` 附加到系统变量 `Path` 的末尾。 |
| Linux | `export PATH=$M2:$PATH` |
| Mac | `export PATH=$M2:$PATH` |

### 第 8 步：验证 Maven 安装

打开控制台，执行以下 `mvn` 命令。

| OS | Task | Command |
| :--- | :--- | :--- |
| Windows | 打开命令控制台 | `c:\> mvn --version` |
| Linux | 打开命令终端 | `$ mvn --version` |
| Mac | 打开终端 | `machine:~ joseph$ mvn --version` |

最后，验证上述命令的输出，应如下表所示。

| OS | Output |
| :--- | :--- |
| Windows | `Apache Maven 2.2.1 (r801777; 2009-08-07 00:46:01+0530)Java version: 1.6.0_21Java home: C:\Program Files\Java\jdk1.6.0_21\jre` |
| Linux | `Apache Maven 2.2.1 (r801777; 2009-08-07 00:46:01+0530)Java version: 1.6.0_21Java home: C:\Program Files\Java\jdk1.6.0_21\jre` |
| Mac | `Apache Maven 2.2.1 (r801777; 2009-08-07 00:46:01+0530)Java version: 1.6.0_21Java home: C:\Program Files\Java\jdk1.6.0_21\jre` |

### 第 9 步：设置 Apache Tomcat

您可以从 [https://tomcat.apache.org/](https://tomcat.apache.org/) 下载最新版本的 `Tomcat`。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 `C:\apache-tomcat-6.0.33` 中，或在 Linux/Unix 上的 `/usr/local/apache-tomcat-6.0.33` 中，并设置指向安装位置的 `CATALINA_HOME` 环境变量。

`Tomcat` 可以通过在 Windows 机器上执行以下命令来启动，也可以直接双击 `startup.bat`

```
%CATALINA_HOME%\bin\startup.bat 
or 
C:\apache-tomcat-6.0.33\bin\startup.bat
```

`Tomcat` 可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动。

```
$CATALINA_HOME/bin/startup.sh 
or 
/usr/local/apache-tomcat-6.0.33/bin/startup.sh
```

成功启动后，可以通过访问 `http://localhost:8080/` 来使用 `Tomcat` 附带的默认 `Web` 应用程序。如果一切正常，那么它将显示以下结果。

![Tomcat 主页](img/e21c05076fb5daa893e929ee2476a82d.png)

有关配置和运行 `Tomcat` 的更多信息可以在此处包含的文档以及 `Tomcat` 网站上找到 - http://tomcat.apache.org

可以通过在 Windows 机器上执行以下命令来停止 `Tomcat`。

```
%CATALINA_HOME%\bin\shutdown 
or 
C:\apache-tomcat-5.5.29\bin\shutdown 
```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来停止 `Tomcat`。

```
$CATALINA_HOME/bin/shutdown.sh 
or 
/usr/local/apache-tomcat-5.5.29/bin/shutdown.sh
```