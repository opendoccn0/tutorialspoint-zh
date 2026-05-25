# Java Swing - 环境设置

* * *

本节将指导您如何在计算机上下载并设置 Java。请按照以下步骤设置环境。

[Java SE 可以通过下载 Java](https://java.sun.com/javase/downloads/index_jdk5.jsp)链接免费获得。因此，您可以根据您的操作系统下载版本。

按照说明下载 Java 并运行 .exe**以**在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录。

## 设置 Windows 2000/XP 的路径

假设您已将 Java 安装在**c:\Program Files\java\jdk**目录中 -

**步骤 1** - 右键单击​​“我的电脑”并选择“属性”。

**步骤 2** - 单击“高级”选项卡下的“环境变量”按钮。

**步骤 3** - 更改“Path”变量，使其也包含 Java 可执行文件的路径。例如，如果路径当前设置为**'C:\WINDOWS\SYSTEM32'**，则将路径更改为**'C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin'**。

## 设置Windows 95/98/ME的路径

假设您已将 Java 安装在**c:\Program Files\java\jdk**目录中 -

**步骤 1** - 编辑**'C:\autoexec.bat'**文件并在末尾添加以下行：**'SET PATH=%PATH%;C:\Program Files\java\jdk\bin'**。

## 设置 Linux、UNIX、Solaris、FreeBSD 的路径

应将环境变量 PATH 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅 Shell 文档。

例如，如果您使用***bash***作为 shell，则可以将以下行添加到末尾**'.bashrc: export PATH=/path/to/java:$PATH'**。

## 流行的 Java 编辑器

要编写 Java 程序，您需要一个文本编辑器。市场上还有更复杂的 IDE。但现在，您可以考虑以下其中一项 -

*   **记事本**- 在 Windows 计算机上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）、TextPad。

*   **Netbeans** - Netbeans 是一个开源且免费的 Java IDE，可以从[https://www.netbeans.org/index.html](https://netbeans.org/index.html)下载。

*   **Eclipse** - Eclipse 也是由 Eclipse 开源社区开发的 Java IDE，可以从[https://www.eclipse.org/](https://www.eclipse.org/)下载。