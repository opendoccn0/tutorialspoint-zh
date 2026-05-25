# Docker - 安装

* * *

让我们来看看每个产品的安装。

## 适用于 Windows 的 Docker

下载安装程序后，双击它启动安装程序，然后按照以下步骤操作。

**步骤 1** - 单击协议条款，然后单击安装按钮继续安装。

![Docker 设置](img/eb84b5bc2f398feff05fb5962d75d800.png)

**步骤 2** - 完成后，单击“完成”按钮完成安装。

![结束](img/cba37d987c390808595ed106545ea7dd.png)

## Docker工具箱

下载安装程序后，双击它启动安装程序，然后按照以下步骤操作。

**步骤 1** - 单击开始屏幕上的“下一步”按钮。

![Docker 工具箱下一步](img/74272b18c092eb7be353ceb77212500d.png)

**步骤 2** - 在下一个屏幕上保留默认位置，然后单击“下一步”按钮。

![目的地位置](img/784faaf8e10d8d3ac96e3329702f5fc3.png)

**步骤 3** - 保留默认组件并单击“下一步”按钮继续。

![选择组件](img/8951a6d61eecd0ac9a1d773925b6e47a.png)

**步骤 4** - 保持其他任务不变，然后单击“下一步”按钮。

![额外任务](img/82456ffd88c9e7c844d965a946c6e4cd.png)

**步骤 5** - 在最后一个屏幕上，单击“安装”按钮。

![安装](img/62598a7b9180e217ebb9193440190bcd.png)

## 使用 Docker 工具箱

现在让我们看看如何使用 Docker Toolbox 来处理 Windows 上的 Docker 容器。第一步是启动 Docker Toolbox 应用程序，安装 Docker Toolbox 时会在桌面上创建快捷方式。

![快速启动终端](img/811c75bf064eecc8f3dd71c8cb2f91fa.png)

接下来，您将看到 Docker 工具箱启动时正在执行的配置。

![Docker 工具箱终端](img/9af3c34e80c433143bf10ffc9ab91d02.png)

完成后，您将看到 Docker 已配置并启动。您将获得 Docker 的交互式 shell。

![交互式外壳](img/7a6a31b023c6b2789a3b0dcc89de089d.png)

为了测试Docker是否正常运行，我们可以使用Docker **run命令**下载并运行一个简单的**HelloWorld Docker容器**。

**Docker run 命令**的工作原理如下：

```
docker run 

```

该命令用于在 Docker 容器中运行命令。

### 句法

```
docker run image

```

### 选项

*   **图像**- 这是用于运行容器的图像的名称。

### 返回值

输出将在所需的容器中运行命令。

### 例子

```
sudo docker run hello-world

```

此命令将下载**hello-world**映像（如果尚不存在），并将**hello-world**作为容器运行。

### 输出

当我们运行上面的命令时，我们将得到以下结果 -

![Docker容器](img/9a5c66a38de5dd4d4aed3c38d8fe0e8f.png)

如果您想在 Windows 上运行 Ubuntu 操作系统，可以使用以下命令下载 Ubuntu 映像 -

```
Docker run –it ubuntu bash

```

**在这里，您通过–it**选项告诉 Docker 以交互模式运行命令。

![Ubuntu 镜像](img/1d7a4c01d679b7ec23659e735638638c.png)

在输出中，您可以看到 Ubuntu 映像已下载并运行，然后您将以 root 用户身份登录 Ubuntu 容器。