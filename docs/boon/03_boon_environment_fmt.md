# Boon - 环境设置

在本章中，我们将了解 Boon 的本地环境设置以及如何在 Windows 2000/XP、Windows 95/98/ME 等环境中设置 Boon 的路径。我们还将了解一些流行的 Java 编辑器以及如何下载 Boon 档案。

## 本地环境设置

如果您仍然愿意为 Java 编程语言设置环境，那么本章将指导您如何在计算机上下载和设置 Java。请按照以下步骤设置环境。

Java SE 可从链接 [www.oracle.com/java/technologies/oracle-java-archive-downloads.html](https://www.oracle.com/java/technologies/oracle-java-archive-downloads.html) 免费获取。因此，您可以根据您的操作系统下载一个版本。

按照说明下载 Java 并运行 `.exe` 以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录。

## Windows 2000/XP 的路径

我们假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中。

*   右键单击“我的电脑”并选择“属性”。
*   单击“高级”选项卡下的“环境变量”按钮。
*   现在，更改 `Path` 变量，使其也包含 Java 可执行文件的路径。例如，如果路径当前设置为 `'C:\WINDOWS\SYSTEM32'`，则将路径更改为 `'C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin'`。

## Windows 95/98/ME 的路径

我们假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中。

*   编辑 `C:\autoexec.bat` 文件并在末尾添加以下行：
    ```
    SET PATH=%PATH%;C:\Program Files\java\jdk\bin
    ```

## Linux、UNIX、Solaris、FreeBSD 的路径

应将环境变量 `PATH` 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

例如，如果您使用 `bash` 作为 shell，那么您可以将以下行添加到 `.bashrc` 的末尾：
```
export PATH=/path/to/java:$PATH
```

## 流行的 Java 编辑器

要编写 Java 程序，您需要一个文本编辑器。市场上有许多复杂的 IDE。但现在，您可以考虑以下其中一项：

*   `记事本` - 在 Windows 计算机上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）、`TextPad`。
*   `Netbeans` - 它是一个开源且免费的 Java IDE，可以从 [www.netbeans.org/index.html](https://netbeans.apache.org/download/index.html) 下载。
*   `Eclipse` - 它也是由 eclipse 开源社区开发的 Java IDE，可以从 [www.eclipse.org](https://www.eclipse.org/) 下载。

## 下载 Boon 档案

从 Maven 存储库下载最新版本的 Boon jar 文件。可在 [https://mvnrepository.com/artifact/io.fastjson/boon](https://mvnrepository.com/artifact/io.fastjson/boon) 获取。在本教程中，下载 `boon-0.34.jar` 并将其复制到 `C:\> boon` 文件夹中。

| 操作系统 | 档案名称 |
| :--- | :--- |
| Windows | `Boon-0.34.jar` |
| Linux | `Boon-0.34.jar` |
| 苹果 | `Boon-0.34.jar` |

## 设置 Boon 环境

将 `BOON` 环境变量设置为指向计算机上存储 Boon jar 的基本目录位置。假设我们已经在各种操作系统上的 Boon 文件夹中提取了 `boon-0.34.jar`，如下所示。

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | 将环境变量 `BOON` 设置为 `C:\Boon` |
| Linux | `导出 BOON=/usr/local/Boon` |
| 苹果 | `导出 BOON=/库/Boon` |

## 设置 CLASSPATH 变量

设置 `CLASSPATH` 环境变量以指向 Boon jar 位置。假设您已将 `boon-0.34.jar` 存储在各种操作系统上的 Boon 文件夹中，如下所示。

| 操作系统 | 输出 |
| :--- | :--- |
| Windows | `设置环境变量 CLASSPATH 为 %CLASSPATH%;%Boon%\boon-0.34.jar;.;` |
| Linux | `导出 CLASSPATH=$CLASSPATH:$BOON/boon-0.34.jar:.` |
| 苹果 | `导出 CLASSPATH=$CLASSPATH:$BOON/boon-0.34.jar:.` |