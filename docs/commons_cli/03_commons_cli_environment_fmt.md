# Apache Commons CLI - 环境设置

在本章中，我们将了解Apache Commons CLI的本地环境设置以及如何为Windows 2000/XP、Windows 95/98/ME等设置Commons CLI的路径。我们还将了解一些流行的java编辑器和如何下载 Commons CLI 存档。

## 本地环境设置

如果您仍然愿意为 Java 编程语言设置环境，那么本章将指导您如何在计算机上下载和设置 Java。请按照以下步骤设置环境。

Java SE 可从链接[https://www.oracle.com/java/technologies/oracle-java-archive-downloads.html](https://www.oracle.com/java/technologies/oracle-java-archive-downloads.html)免费获取。因此，您可以根据您的操作系统下载版本。

按照说明下载 Java 并运行 `.exe` 以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录。

## Windows 2000/XP 的路径

我们假设您已将 Java 安装在`c:\Program Files\java\jdk`目录中。

*   右键单击`“我的电脑”`并选择`“属性”`。
*   单击`“高级”`选项卡下的`“环境变量”`按钮。
*   现在，更改`“Path”`变量，以便它也包含 Java 可执行文件的路径。例如，如果路径当前设置为`'C:\WINDOWS\SYSTEM32'`，则将路径更改为`'C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin'`。

## Windows 95/98/ME 的路径

我们假设您已将 Java 安装在`c:\Program Files\java\jdk`目录中。

*   编辑`'C:\autoexec.bat'`文件并在末尾添加以下行 - `'SET PATH = %PATH%; C:\Program Files\java\jdk\bin'`。

## Linux、UNIX、Solaris、FreeBSD 的路径

环境变量 `PATH` 应设置为已安装 Java 二进制文件的位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

例如，如果您使用 `bash` 作为 shell，那么您可以将以下行添加到`.bashrc`的末尾：`export PATH=/path/to/java:$PATH`

## 流行的 Java 编辑器

要编写 Java 程序，您需要一个文本编辑器。市场上有许多复杂的 IDE。但现在，您可以考虑以下其中一项 -

*   **记事本** - 在 Windows 计算机上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）、TextPad。
*   **Netbeans** - 它是一个开源且免费的 Java IDE，可以从[www.netbeans.org/index.html](https://www.netbeans.org/index.html)下载。
*   **Eclipse** - 它也是由 eclipse 开源社区开发的 Java IDE，可以从[www.eclipse.org](https://www.eclipse.org/)下载。

## 下载通用 CLI 存档

[从commons-cli-1.4-bin.zip](https://commons.apache.org/proper/commons-cli/download_cli.cgi)下载最新版本的 Apache Common CLI jar 文件。在编写本教程时，我们已经下载了 `commons-cli-1.4-bin.zip` 并将其复制到 `C:\>Apache` 文件夹中。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `commons-cli-1.4-bin.zip` |
| Linux | `commons-cli-1.4-bin.tar.gz` |
| 苹果 | `commons-cli-1.4-bin.tar.gz` |

## Apache 通用 CLI 环境

将`APACHE_HOME`环境变量设置为指向计算机上存储 Apache jar 的基本目录位置。假设我们已经在各种操作系统上的 Apache 文件夹中提取了 `commonscollections4-4.1-bin.zip`，如下所示 -

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量 `APACHE_HOME` 设置为 `C:\Apache` |
| Linux | `export APACHE_HOME = /usr/local/Apache` |
| 苹果 | `export APACHE_HOME = /Library/Apache` |

## 类路径变量

将`CLASSPATH`环境变量设置为指向 Common CLI jar 位置。假设您已将 `commons-cli-1.4.jar` 存储在各种操作系统上的 Apache 文件夹中，如下所示 -

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量`CLASSPATH`设置为`%CLASSPATH%;%APACHE_HOME%\commons-cli-1.4.jar;.;` |
| Linux | `export CLASSPATH = $CLASSPATH:$APACHE_HOME/commons-cli-1.4.jar:.` |
| 苹果 | `export CLASSPATH = $CLASSPATH:$APACHE_HOME/commons-cli-1.4.jar:.` |