# Kali Linux - 安装和配置

* * *

Kali Linux 是道德黑客最好的安全包之一，包含一组按类别划分的工具。它是一个开源的，其官方网页是[https://www.kali.org。](https://www.kali.org/)

一般来说，Kali Linux 可以作为操作系统安装在机器上，作为虚拟机，我们将在下一节中讨论。安装 Kali Linux 是一个实用的选择，因为它提供了更多工作和组合工具的选项。您还可以创建实时启动 CD 或 USB。所有这些都可以在以下链接中找到：[https://www.kali.org/downloads/](https://www.kali.org/downloads/)

**BackTrack**是 Kali Linux 发行版的旧版本。最新版本是 Kali 2016.1，并且更新非常频繁。

![Linux发行版](img/b52ccd1e788cd309d93208f4f11d7195.png)

安装 Kali Linux -

*   首先，我们将下载 Virtual box 并安装它。
*   稍后，我们将下载并安装 Kali Linux 发行版。

## 下载并安装 Virtual Box

当您想在 Kali Linux 上测试您不确定的东西时，Virtual Box 特别有用。当您想尝试未知的软件包或测试代码时，在 Virtual Box 上运行 Kali Linux 是安全的。

在 Virtual Box 的帮助下，您可以在系统上安装 Kali Linux（不是直接安装在硬盘中）以及主要操作系统（可以是 MAC、Windows 或其他版本的 Linux）。

让我们了解如何在系统上下载并安装 Virtual Box。

**步骤 1** - 要下载，请访问[https://www.virtualbox.org/wiki/Downloads](https://www.virtualbox.org/wiki/Downloads)。根据您的操作系统，选择正确的软件包。在这种情况下，它将是 Windows 的第一个，如以下屏幕截图所示。

![虚拟盒首页](img/4709da0d0f28fdfa8578d1ea5c7e8d42.png)

**步骤 2** - 单击**“下一步”**。

![设置](img/25c9042a4c96d345de5507946705989c.png)

**步骤 3** - 下一页将为您提供选择要安装应用程序的位置的选项。在这种情况下，让我们将其保留为默认值，然后单击**“下一步”**。

![自定义设置](img/84dfe5741d6ae1f3b6eff9cb06f4d002.png)

**步骤 4** - 单击**“下一步”** ，将弹出以下**自定义设置屏幕截图。**选择您想要安装的功能，然后单击“下一步”。

![定制功能](img/a4ca42dbd0eca1bb9e8574eed57bb5d9.png)

**步骤 5** - 单击**“是”**继续安装。

![网络接口](img/34d77e69d032c4d7616b296588441b9f.png)

**步骤 6** -弹出**“准备安装”屏幕。**单击安装。

![准备安装](img/8c613790cac9f41e50057c80cdb98b02.png)

**步骤 7** - 单击**“完成”**按钮。

![完成安装](img/014bc44eb444ecbb875d4a098b59d144.png)

Virtual Box 应用程序现在将打开，如以下屏幕截图所示。现在我们已准备好安装本手册的其余主机，这也建议用于专业用途。

![虚拟管理器](img/e802e4901ed9897b535ae5ee1848774a.png)

## 安装 Kali Linux

现在我们已经成功安装了 Virtual Box，让我们继续下一步并安装 Kali Linux。

**步骤 1** - 从其官方网站下载 Kali Linux 软件包：[https://www.kali.org/downloads/](https://www.kali.org/downloads/)

![进攻性安全](img/3e741b8d6b4d6db91ed0d8597fac29f7.png)

**步骤 2** - 单击**VirtualBox → 新建**，如以下屏幕截图所示。

![机器新](img/b9893a6dc90beba8f541bf650d25ded4.png)

**步骤 3** - 选择正确的**虚拟硬盘文件**，然后单击**“打开”**。

![硬盘文件](img/df434b55a12df8ed3889c465c9b8695c.png)

**步骤 4** - 弹出以下屏幕截图。单击**创建**按钮。

![创造](img/54172e878736dfe5a3e06f20eadb4ccf.png)

**步骤 5** - 启动 Kali 操作系统。默认用户名是**root**，密码是**toor**。

![卡利操作系统](img/6c1feff06a3172b60b7014ad69688231.png)

## 更新卡利

不断将 Kali Linux 及其工具更新到新版本以保持功能非常重要。以下是更新 Kali 的步骤。

**步骤 1** - 转到应用程序 → 终端。然后，输入“apt-get update”，更新将会发生，如下图所示。

![应用](img/7bc1549ce5e6a3fecab0972c3e3b2436.png)

![终端](img/c19b997b0ad8ce51dc180cdd7578bf7f.png)

**步骤 2** - 现在要升级工具，请输入“apt-get update”，然后将下载新软件包。

![升级](img/c952cc24311cd86e569a533b6cd18e50.png)

**步骤 3** - 它将询问您是否要继续。输入**“Y”**和**“Enter”**。

![输入 Y](img/1de57614e9fb88a4788cc549f9e859cf.png)

**步骤 4** - 要升级到较新版本的操作系统，请键入**“apt-get distupgrade”**。

![远程升级](img/1103b3aedbac5e00ed956b5c519f8010.png)

## 实验室设置

本节我们将搭建另一台测试机，借助Kali Linux的工具进行测试。

**步骤 1** - 下载**Metasploitable**，这是一台 Linux 机器。可以从**Rapid7**官方网页下载：[https://information.rapid7.com/metasploitabledownload.html ?LS=1631875&CS=web](https://information.rapid7.com/metasploitable-download.html?LS=1631875&CS=web)

![元分析](img/6984d159da78fcdbe6a056d86074f106.png)

**第 2 步**- 提供您的详细信息进行注册。填写完上面的表格后，我们就可以下载软件了。

![注册](img/29adedf35ff41640473943a064eb51d0.png)

**步骤 3** - 单击**VirtualBox → 新建**。

![机器新](img/b9893a6dc90beba8f541bf650d25ded4.png)

**步骤 4** - 单击**“使用现有虚拟硬盘文件”**。**浏览您下载Metasploitable 的**文件并单击**Open**。

![现有硬盘](img/218222d1abf69ead0d6d734437b1290c.png)

**步骤 5** - 弹出创建虚拟机的屏幕。单击“创建”。

![机器弹出窗口](img/4b0adf4a1bbbbf199b38b0a336b7d19c.png)

默认用户名是**msfadmin**，密码是**msfadmin**。

![登录详细信息](img/b0b6d91d4708a8371f22637378bed27c.png)