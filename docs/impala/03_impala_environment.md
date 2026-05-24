# Impala - 环境

* * *

本章介绍安装 Impala 的先决条件，以及如何在系统中下载、安装和设置**Impala 。**

与Hadoop及其生态系统软件类似，我们需要在Linux操作系统上安装Impala。由于cloudera 发布了Impala，因此可以通过**Cloudera Quick Start VM 来使用它。**

本章介绍如何下载**Cloudera Quick Start VM**并启动 Impala。

## 下载Cloudera快速启动VM

按照下面给出的步骤下载最新版本的**Cloudera QuickStartVM**。

### 步骤1

打开cloudera网站主页[http://www.cloudera.com/](http://www.cloudera.com/)。您将看到如下所示的页面。

![Cloudera网站首页](img/9f4445dd92ed33b287f191435bf5d66d.png)

### 第2步

单击cloudera主页上的**登录**链接，这会将您重定向到登录页面，如下所示。

![登录页面](img/13ff94b87bf0a64eb52fc7b4c1a90ffd.png)

如果您尚未注册，请单击**“立即注册”**链接，该链接将为您提供**帐户注册表**。在那里注册并登录 cloudera 帐户。

### 步骤3

登录后，单击以下快照中突出显示的**“下载”链接，打开 cloudera 网站的下载页面。**

![下载链接](img/a19befb50e2fce2750f496e17bf11882.png)

### 第 4 步 - 下载 QuickStartVM

单击**“立即下载”**按钮下载 cloudera **QuickStartVM**，如以下快照中突出显示的

**![下载快速入门VM](img/8472119271886dbb486cae4468afb610.png)

**这会将您重定向到QuickStart VM**的下载页面。

![下载页面快速入门VM](img/261c44a57d34ce3076f3f62b5b6a14da.png)

单击“**立即获取一个”**按钮，接受许可协议，然后单击“提交”按钮，如下所示。

![提交按钮](img/9db2251e8c4ff7d35d7edc6474ecc3fe.png)

Cloudera 提供其 VM 兼容的 VMware、KVM 和 VIRTUALBOX。选择所需的版本。在我们的教程中，我们使用虚拟盒演示**Cloudera QuickStartVM**设置，因此单击**VIRTUALBOX 下载**按钮，如下面给出的快照所示。

![虚拟盒下载](img/1d374f3cc6b04abc35281db1c97dfc31.png)

**这将开始下载名为cloudera-quickstart-vm-5.5.0-0-virtualbox.ovf 的**文件，这是一个虚拟框映像文件。

## 导入 Cloudera QuickStartVM

下载**cloudera-quickstart-vm-5.5.0-0-virtualbox.ovf**文件后，我们需要使用virtual box导入它。为此，首先，您需要在系统中安装 virtual box。按照以下步骤导入下载的图像文件。

### 步骤1

从以下链接下载 virtual box 并安装[https://www.virtualbox.org/](https://www.virtualbox.org/)

### 第2步

打开虚拟盒子软件。单击**“文件”**并选择**“导入设备”**，如下所示。

![虚拟盒软件](img/478997290969bec63a965104f4c5f1ec.png)

### 步骤3

单击**“导入设备”**后，您将看到“导入虚拟设备”窗口。选择下载的图像文件的位置，如下所示。

![进口设备窗口](img/59498ad2e9d44add4df22a1368155dfe.png)

导入**Cloudera QuickStartVM**镜像后，启动虚拟机。该虚拟机安装了 Hadoop、cloudera Impala 和所有必需的软件。VM 的快照如下所示。

![虚拟机快照](img/8a5ca80ea7b19df3a994adb8be055c63.png)

## 启动 Impala Shell

要启动 Impala，请打开终端并执行以下命令。

```
[cloudera@quickstart ~] $ impala-shell

```

这将启动 Impala Shell，并显示以下消息。

```
Starting Impala Shell without Kerberos authentication 
Connected to quickstart.cloudera:21000 
Server version: impalad version 2.3.0-cdh5.5.0 RELEASE (build
0c891d79aa38f297d244855a32f1e17280e2129b) 
********************************************************************************
 Welcome to the Impala shell. Copyright (c) 2015 Cloudera, Inc. All rights reserved. 
(Impala Shell v2.3.0-cdh5.5.0 (0c891d7) built on Mon Nov 9 12:18:12 PST 2015)

Press TAB twice to see a list of available commands. 
******************************************************************************** 
[quickstart.cloudera:21000] >

```

**注意**- 我们将在后面的章节中讨论所有 impala-shell 命令。

## Impala 查询编辑器

除了**Impala shell**之外，您还可以使用 Hue 浏览器与 Impala 进行通信。安装CDH5并启动Impala后，如果打开浏览器，您将看到如下所示的cloudera主页。

![Cloudera 主页](img/da36b390c556426f90f7382d34f590b3.png)

现在，单击书签**Hue**打开 Hue 浏览器。单击后，您可以看到 Hue 浏览器的登录页面，使用凭证 cloudera 和 cloudera 进行登录。

![色相浏览器](img/795036d0b0132a5169668a49b724dcb5.png)

登录Hue浏览器后，您可以看到如下图的Hue浏览器快速启动向导。

![快速启动向导](img/e2aad95194c2db8101f772e2a94d88c7.png)

单击**“查询编辑器”**下拉菜单时，您将获得 Impala 支持的编辑器列表，如以下屏幕截图所示。

![查询编辑器](img/8520d46b5f30caedf0c0bb1dfbbfcbd7.png)

单击下拉菜单中的**Impala ，您将获得如下所示的 Impala 查询编辑器。**

![Impala 查询编辑器](img/42f30794233b5f334795424f3c1069be.png)**