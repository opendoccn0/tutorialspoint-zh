# Intellij Idea - 安装与配置

* * *

在本章中，我们将了解如何安装和配置 IntelliJ IDEA。该过程的第一步从选择版本开始。根据您的要求，您可以下载社区版或终极版。顾名思义，社区版是完全免费的，我们也可以将其用于商业开发。不过，终极版是付费版本，我们可以免费评估**30**天。

## 在 Windows 上安装

IntelliJ 与 2003 年之前的几乎所有 Windows 版本兼容。完整列表为：Windows 10/8/7/Vista/2003/XP。建议您在 Windows 上安装 IntelliJ 之前关闭所有其他应用程序。

### 系统要求

*   为了实现无缝性能，建议至少使用 2 GB RAM 容量。

*   为了获得更好的可视化效果，建议使用 1024x768 屏幕分辨率。

*   至少 300 MB 磁盘空间用于安装，另外 1 GB 用于缓存。

### 下载与安装

*   **下载**- 您可以从其官方网站下载 Windows 安装程序。

*   **安装**- 让我们从安装开始，然后是配置步骤。IntelliJ 的安装与其他软件包类似。只需双击安装程序并按照屏幕上的说明即可完成安装过程。

## 在 Linux 上安装

在Linux平台上安装IntelliJ，需要注意的是，没有捆绑32位JDK，因此建议使用64位系统。

### 系统要求

*   GNOME、KDE ​​或 XFCE 桌面环境

*   建议至少 2 GB RAM 以实现无缝使用

*   300 MB 磁盘空间用于安装，另外 1 GB 用于缓存

*   为了获得更好的可视化效果，建议使用 1024x768 屏幕分辨率

### 下载与安装

*   **下载**- 您可以从其官方网站下载 IntelliJ for Linux。

*   **安装**- 我们已经下载了 tar.gz 包。请注意，在我们的示例中，捆绑包的名称是 ideaIC-2017.2.5.tar.gz。它可能会随版本/版本而变化。请使用适当的捆绑包名称。

```
First extract it using following command:
$ tar xvf ideaIC-2017.2.5.tar.gz
It will create new directory with idea-IC-172.4343.14 name. 
Now change directory to idea-IC-172.4343.14/bin/ and execute idea.sh shell script as shown below:
$ cd idea-IC-172.4343.14/bin/
$ ./idea.sh
Follow on-screen instructions to complete installation procedure.

```

## 配置 IntelliJ

两个平台上的配置步骤相似。要开始配置，请启动 IntelliJ 应用程序。或者，您可以从此向导**导入现有配置。**单击下一步按钮继续。

**步骤1** - 如果您使用的是终极版，则会弹出许可证激活窗口。选择免费评估选项，然后单击评估按钮，如下图所示。

![许可证激活](img/6d677f1ef9fb9bfbc022d046bccb6134.png)

**步骤 2** - 接受许可协议以继续并按照屏幕上的说明启动 IntelliJ。您将看到 IntelliJ 的欢迎屏幕。

**步骤 3** - 现在，是时候使用 IntelliJ 配置 Java 开发工具包（下文中，我们将其称为 JDK）了。如果尚未安装 JDK，请按照此处的说明进行[操作](https://www.tutorialspoint.com/java/java_environment_setup.htm)。

*   在欢迎屏幕上，单击“配置”

*   从下拉列表中选择“项目默认值”

*   选择“项目结构”选项

![项目结构](img/a83e469ff318e8c37c119de841dce6ff.png)

*   从“平台设置”菜单中选择“SDK”选项。

*   单击“加号”图标并选择“JDK”选项。

*   选择 JDK 的主目录并按照屏幕上的说明进行操作。

![平台设置](img/96e4920c10b745c500d8bcbdb9839a83.png)