# SL4A - 使用 Eclipse

* * *

本章将引导您了解 Eclipse IDE 的基础知识并配置它以开发适用于 Android 的 Python 脚本。

## Eclipse 基础知识

Eclipse 是一个具有许多功能和选项的应用程序。第一次启动该程序时，欢迎屏幕将迎接您。Eclipse 使用许多基本概念和术语来解决程序的不同功能和操作。

其中一些术语解释如下 -

**Workbench** - 它标识 Eclipse 应用程序的整体窗口。它包含多个子窗口，每个窗口包含多个选项卡。

**工作区**- 它是指系统文件系统上保存使用 Eclipse 创建的项目的位置。

![工作区启动器](img/bbaf7a790369fd38e3eef452fbec3b88.png)

**视角**- 菜单和窗口在任何时间打开是一种个人偏好。Eclipse 有许多针对典型用途配置的透视图，例如编写代码、调试等。当您的活动发生变化时，您还可以切换到不同的透视图。视角也是可定制的。

## 安装 Eclipse 插件

需要配置 Eclipse 才能开发 SL4A 应用程序。在主机上成功安装先决条件后，必须添加以下 Eclipse 插件 -

*   适用于 Eclipse 的 ADT 插件（可在 [http://dl-ssl.google.com/android/eclipse/](http://dl-ssl.google.com/android/eclipse/)获取）

*   适用于 Eclipse 的 Python 插件（可从[http://pydev.org/updates](http://www.pydev.org/updates/)获取）

以下步骤可用于在 Eclipse 上安装插件 -

*   **步骤 1** - 单击**“帮助”**。

*   **步骤 2** - 选择**安装新软件**。

*   **步骤 3** - 单击**添加**。

*   **步骤 4** - 指定访问插件的名称和 URL。单击**“确定”**。

*   **步骤 5** - 选择所有工具并单击**Next**。插件安装开始

![添加存储库](img/7ae5b35f10921a769986cf05de8b2fa3.png)

## Eclipse 中的 Python 解释器

按照给定的步骤在 Eclipse 中配置 Python 解释器。

*   **步骤 1** - 选择**Windows** →**首选项**。

*   **步骤 2** - 转到**PyDev** →**解释器**→ **Python**。

*   **步骤 3** - 单击**新建**按钮。

*   **步骤 4** - 指定解释器的名称。在位置字段中，输入 python.exe 的路径。例如，C:\Python26\python.exe

*   **步骤 5** - 单击**“确定”**。

![Python 解释器 Eclipse](img/81d9ea4d359fe2267879b6e988611601.png)