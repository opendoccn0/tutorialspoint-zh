# SAS - 环境

SAS Institute Inc. 发布了免费的 `SAS University Edition`，足以学习 SAS 编程。它提供了您在 BASE SAS 编程中需要学习的所有功能，从而使您能够学习任何其他 SAS 组件。

下载和安装 `SAS University Edition` 的过程非常简单。它可以作为需要在虚拟环境中运行的虚拟机使用。您需要先在 PC 中安装虚拟化软件，然后才能运行 SAS 软件。在本教程中，我们将使用 `VMware`。以下是下载、设置 SAS 环境和验证安装的步骤的详细信息。

## 下载 SAS 大学版

`SAS University Edition` 可从 URL [SAS University Edition](https://www.sas.com/en_us/software/university-edition/download-software.html) 下载。在开始下载之前，请向下滚动以阅读系统要求。访问此 URL 时会出现以下屏幕。

![SAS_environment_download_link](img/2c45ef29b37547614098fada7f2a16c8.png)

### 设置虚拟化软件

在同一页面上向下滚动以找到安装 step-1。此步骤提供获取适合您的虚拟化软件的链接。如果您的系统中已经安装了这些软件中的任何一个，则可以跳过此步骤。

![SAS_environment2_vm_options](img/cf1d9f58523a363a49b7f414b73ddf6c.png)

### 快速启动虚拟化软件

如果您对虚拟化环境完全陌生，您可以通过步骤 2 中提供的以下指南和视频来熟悉它。如果您已经熟悉的话，您可以再次跳过此步骤。

![SAS_environment3_vm_guides_videos](img/fa4ea23910f33662371f2704f6a4836c.png)

### 下载 Zip 文件

在步骤 3 中，您可以选择与您所拥有的虚拟化环境兼容的 `SAS University Edition` 的适当版本。它以 zip 文件形式下载，名称类似于 `unvbasicvapp__9411005__vmx__en__sp0__1.zip`

![SAS_environment4_vm_download](img/69d258bdecf19541297036d539e4ac20.png)

### 解压 zip 文件

需要解压上面的 zip 文件并将其存储在适当的目录中。在我们的例子中，我们选择了 `VMware` zip 文件，解压后显示以下文件。

![SAS_environment5_file_unzip](img/552f63fb96117858a70f85db23f9a7e2.png)

### 加载虚拟机

启动 `VMware` 播放器（或工作站）并打开以扩展名 `.vmx` 结尾的文件。出现以下屏幕。请注意分配给虚拟机的内存和硬盘空间等基本设置。

![SAS_environment6_vm_machine](img/bc9ec26afa470371c00b8c9cbf2ccb80.png)

### 打开虚拟机电源

单击绿色箭头标记旁边的**“启动此虚拟机”**以启动虚拟机。出现以下屏幕。

![SAS_environment7_vm_machine_poweron](img/c1faff1d9a812ff84ccf20ebc9bb557c.png)

当 SAS 虚拟机处于加载状态时，会出现以下屏幕，之后运行的虚拟机会提示转到将打开 SAS 环境的 URL 位置。

![SAS_environment8_vm_running](img/ec838d22ce1d627951144485312a7dc2.png)

### 启动 SAS 工作室

打开一个新的浏览器选项卡并加载上述 URL（每台电脑的 URL 有所不同）。出现以下屏幕，表明 SAS 环境已准备就绪。

![SAS_environment9_vm_start_studio](img/1d8dd8bd139cd84712c2a649681a2ed5.png)

## SAS 环境

单击**“启动 SAS Studio”**后，我们将获得 SAS 环境，默认情况下该环境以可视化编程器模式打开，如下所示。

![SAS_environment10_vm_visual_programming](img/2360e8274bc0b58a3b1c2d7ff40b7295.png)

我们还可以通过单击下拉菜单将其更改为 SAS 程序员模式。

![SAS_environment11_vm_SAS_Programmer](img/efcb776972737ade3c3748ed61dae389.png)

现在我们准备编写 SAS 程序。