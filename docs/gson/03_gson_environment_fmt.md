# Gson - 环境设置

## 本地环境设置

如果您仍然想为 Java 编程语言设置本地环境，那么本节将指导您如何在计算机上下载和设置 Java。请按照以下步骤设置环境。

Java SE 可以通过[下载 Java](https://www.oracle.com/technetwork/java/archive-139210.html)链接免费获得。因此，您可以根据您的操作系统下载一个版本。

按照说明下载 Java 并运行 `.exe` 以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向其正确的安装目录。

### 在 Windows 2000/XP 中设置路径

假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中：

*   右键单击“我的电脑”并选择“属性”。
*   单击“高级”选项卡下的“环境变量”按钮。
*   接下来，更改“Path”变量，使其也包含 Java 可执行文件的路径。例如，如果路径当前设置为 `C:\WINDOWS\SYSTEM32`，则将路径更改为 `C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin`。

### 在 Windows 95 / 98 / ME 中设置路径

假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中：

*   编辑 `C:\autoexec.bat` 文件并在末尾添加以下行：`SET PATH=%PATH%;C:\Program Files\java\jdk\bin`

### 设置 Linux、UNIX、Solaris、FreeBSD 的路径

环境变量 `PATH` 应设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

例如，如果您使用 bash 作为 shell，那么您可以将以下行添加到 `.bashrc` 的末尾：`export PATH=/path/to/java:$PATH`

## 流行的 Java 编辑器

要编写 Java 程序，您需要一个文本编辑器。市场上有很多复杂的 IDE。但现在，您可以考虑以下其中一项：

*   `记事本` - 在 Windows 上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）或 TextPad。
*   `Netbeans` - 它是一个开源且免费的 Java IDE，可以从 [https://netbeans.org/index.html](https://netbeans.org/index.html) 下载。
*   `Eclipse` - 它也是由 Eclipse 开源社区开发的 Java IDE，可以从 [https://www.eclipse.org/](https://www.eclipse.org/) 下载。

## 下载 Gson 存档

从 `gson-2.3.1.jar` 下载最新版本的 Gson jar 文件。在编写本教程时，我们下载了 `gson-2.3.1.jar` 并将其复制到 `C:\>gson` 文件夹中。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `gson-2.3.1.jar` |
| Linux | `gson-2.3.1.jar` |
| 苹果 | `gson-2.3.1.jar` |

## 设置 Gson 环境

设置 `GSON_HOME` 环境变量以指向计算机上存储 Gson jar 的基本目录位置。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量 `GSON_HOME` 为 `C:\gson` |
| Linux | `export GSON_HOME=/usr/local/gson` |
| 苹果 | `export GSON_HOME=/库/gson` |

## 设置 CLASSPATH 变量

设置 `CLASSPATH` 环境变量以指向 Gson jar 位置。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量 `CLASSPATH` 为 `%CLASSPATH%;%GSON_HOME%\gson-2.3.1.jar;.;` |
| Linux | `export CLASSPATH=$CLASSPATH:$GSON_HOME/gson-2.3.1.jar:.` |
| 苹果 | `export CLASSPATH=$CLASSPATH:$GSON_HOME/gson-2.3.1.jar:.` |