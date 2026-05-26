# Flex - 环境设置

本教程将指导您如何准备开发环境以开始使用 Adobe Flex Framework。本教程还将教您如何在安装 Flex Framework 之前在计算机上安装 JDK 和 Adobe Flash Builder。

## 系统要求

FLEX 需要 JDK 1.4 或更高版本，因此第一个要求是在您的计算机中安装 JDK。

| JDK | 1.4或以上。 |
| --- | --- |
| 记忆 | 没有最低要求。 |
| 磁盘空间 | 没有最低要求。 |
| 操作系统 | 没有最低要求。 |

按照给定的步骤设置您的环境，以开始 Flex 应用程序开发。

### 第 1 步 - 验证计算机上的 Java 安装

现在打开控制台并执行以下`java`命令。

| 操作系统 | 任务 | 命令 |
| --- | --- | --- |
| Windows | 打开命令控制台 | `c:\> java -版本` |
| Linux | 打开命令终端 | `$ java -版本` |
| 苹果 | 打开终端 | `机器：~ Joseph$ java -版本` |

让我们验证所有操作系统的输出 -

| 操作系统 | 生成的输出 |
| --- | --- |
| Windows | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| Linux | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM) 客户端 VM（内部版本 17.0-b17，混合模式，共享）` |
| 苹果 | `java版本“1.6.0_21”Java(TM) SE 运行时环境（版本 1.6.0_21-b07）Java HotSpot(TM)64 位服务器 VM（内部版本 17.0-b17，混合模式，共享）` |

### 第 2 步 - 设置 Java 开发工具包 (JDK)

如果您尚未安装 Java，则可以从 Oracle 的 Java 站点[Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)安装 Java 软件开发工具包 (SDK) 。您将在下载的文件中找到安装 JDK 的说明，然后按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

设置`JAVA_HOME`环境变量以指向计算机上安装 Java 的基本目录位置。例如 -

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量`JAVA_HOME`为`C:\Program Files\Java\jdk1.6.0_21` |
| Linux | `导出 JAVA_HOME=/usr/local/java-current` |
| 苹果 | `导出 JAVA_HOME=/Library/Java/Home` |

将 Java 编译器位置附加到系统路径。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将字符串 `;%JAVA_HOME%\bin` 附加到系统变量 `Path` 的末尾。 |
| Linux | `导出路径=$PATH:$JAVA_HOME/bin/` |
| 苹果 | 不需要 |

### 第 3 步 - 设置 Adobe Flash Builder 4.5

本教程中的所有示例都是使用 Adobe Flash Builder 4.5 Professional IDE 试用版编写的。因此，建议您在计算机上安装最新版本的 Adobe Flash Builder。另外，检查操作系统的兼容性。

要安装 Adobe Flash Builder IDE，请从[https://www.adobe.com/in/products/flash-builder.html](https://www.adobe.com/in/products/flash-builder.html)下载最新的 Adobe Flash Builder 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 `C:\flash-builder` 中，或在 Linux/Unix 上的 `/usr/local/flash-builder` 中，最后适当地设置 `PATH` 变量。

当您在 Windows 计算机上执行以下命令时，或者只需双击 `FlashBuilder.exe` 时，Flash Builder 将启动

```
%C:\flash-builder\FlashBuilder.exe
```

Flash Builder 可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$/usr/local/flash-builder/FlashBuilder
```

Adobe Flash Builder 试用版可以使用 60 天。只需接受条款和条件，并跳过初始注册步骤即可继续使用 IDE。为了我们的理解，我们将试用版用于教学目的。

成功启动后，如果一切正常，那么它应该显示以下结果 -

![FlashBuilder 主页](img/81429c973fe1fa93dd491014fe9858ed.png)

Adobe Flash Builder 预先配置了 FLEX SDK。我们在示例中使用与 Adobe Flash Builder 4.5 捆绑在一起的 FLEX SDK 4.5。

### 第 4 步 – 设置 Apache Tomcat

您可以从[https://tomcat.apache.org/](https://tomcat.apache.org/)下载最新版本的 Tomcat 。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上位于 `C:\apache-tomcat-6.0.33` 中，或在 Linux/Unix 上位于 `/usr/local/apache-tomcat-6.0.33` 中，并设置指向安装位置的 `CATALINA_HOME` 环境变量。

Tomcat可以通过在Windows机器上执行以下命令来启动，也可以直接双击`startup.bat`

```
%CATALINA_HOME%\bin\startup.bat 
or 
C:\apache-tomcat-6.0.33\bin\startup.bat 
```

Tomcat 可以通过在 UNIX（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$CATALINA_HOME/bin/startup.sh 
Or 
/usr/local/apache-tomcat-6.0.33/bin/startup.sh
```

成功启动后，可以通过访问`http://localhost:8080/`来使用 Tomcat 附带的默认 Web 应用程序。如果一切正常，那么它应该显示以下结果 -

![雄猫主页](img/83ff58a0c86272ca29dd0de15890957c.png)

有关配置和运行 Tomcat 的更多信息可以在此处包含的文档以及 Tomcat 网站上找到：http://tomcat.apache.org

可以通过在 Windows 机器上执行以下命令来停止 Tomcat -

```
%CATALINA_HOME%\bin\shutdown
Or
C:\apache-tomcat-5.5.29\bin\shutdown
```

可以通过在 UNIX（Solaris、Linux 等）机器上执行以下命令来停止 Tomcat -

```
$CATALINA_HOME/bin/shutdown.sh
Or
/usr/local/apache-tomcat-5.5.29/bin/shutdown.sh
```