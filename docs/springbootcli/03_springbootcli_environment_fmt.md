# Spring Boot CLI - 环境设置

* * *

Spring是一个基于Java的框架；因此，我们需要先安装JDK。以下是设置 Spring Boot CLI 以及 JDK 安装所需的步骤。

## 步骤 1 设置 Java 开发工具包 (JDK)

[您可以从 Oracle 的 Java 站点 - Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载最新版本的 SDK 。您将在下载的文件中找到安装 JDK 的说明，按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 Windows 并已将 JDK 安装在 `C:\jdk-11.0.11` 中，则必须将以下行放入 `C:\autoexec.bat` 文件中。

```
set PATH=C:\jdk-11.0.11;%PATH% 
set JAVA_HOME=C:\jdk-11.0.11

```

或者，在 Windows NT/2000/XP 上，您必须右键单击“我的电脑”，选择“属性”→“高级”→“环境变量”。然后，您必须更新 `PATH` 值并单击“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 `/usr/local/jdk-11.0.11` 中并且您使用 C shell，则必须将以下内容放入 `.cshrc` 文件中。

```
setenv PATH /usr/local/jdk-11.0.11/bin:$PATH 
setenv JAVA_HOME /usr/local/jdk-11.0.11

```

## 第 2 步 - 安装 Spring Boot CLI

[您可以从https://repo.spring.io/release/org/springframework/boot/spring-boot-cli/](https://repo.spring.io/release/org/springframework/boot/spring-boot-cli/)下载最新版本的 Spring Boot CLI API 作为 ZIP 存档。下载安装程序后，将 zip 发行版解压到方便的位置。例如，`Windows 上的 E:\Test\spring-boot-cli-2.6.3` 或 `Linux/Unix 上的 /usr/local/spring-boot-cli-2.6.3` 。

确保在此目录中正确设置 `CLASSPATH` 变量，否则在运行应用程序时将遇到问题。

或者在命令提示符中临时设置路径来运行 Spring Boot 应用程序，如下所示 -

```
E:/Test/> set path=E:\Test\spring-boot-cli-2.6.3-bin\spring-2.6.3\bin;%PATH%

```

## 第 3 步 - 验证安装

在命令提示符下运行以下命令来验证安装 -

```
E:/Test/> spring --version

```

它应该打印以下输出，确认安装成功 -

```
Spring CLI v2.6.3

```