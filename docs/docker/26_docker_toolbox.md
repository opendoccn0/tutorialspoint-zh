# Docker-工具箱

* * *

在介绍章节中，我们已经看到了Windows上Docker工具箱的安装。Docker 工具箱的开发是为了让 Docker 容器可以在 Windows 和 MacOS 上运行。Windows 上工具箱的站点是[https://docs.docker.com/docker-for-windows/](https://docs.docker.com/docker-for-windows/)

![Windows 上的工具箱](img/781ba49466fd525ffeec952cfdfd4b20.png)

对于 Windows，您需要启用启用了 Hyper-V 的 Windows 10 或 Windows Server 2016。

该工具箱由以下组件组成 -

*   **Docker 引擎**- 用作运行 Docker 容器的基本引擎或 Docker 守护进程。

*   **Docker Machine** - 用于运行 Docker 机器命令。

*   **Docker Compose**用于运行 Docker compose 命令。

*   **Kinematic** - 这是为 Windows 和 Mac OS 构建的 Docker GUI。

*   **Oracle虚拟机**

现在让我们讨论 Docker 工具箱可以进行的不同类型的活动。

## 在 Powershell 中运行

**借助 Windows 10 上的 Docker 工具箱，您现在可以在powershell**之外运行 Docker 命令。如果您在 Windows 上打开 powershell 并输入 Docker 版本的命令，您将获得有关已安装的 Docker 版本的所有必需详细信息。

![Windows Powershell](img/ab9cd7a34d51c2c2ddf4a7cbb56ca72e.png)

## 拉取镜像并运行容器

您现在还可以从 Docker Hub 提取映像并在 powershell 中运行容器，就像在 Linux 中一样。以下示例将简要展示 Ubuntu 映像的下载以及从映像运行容器的过程。

第一步是使用 Docker **pull**命令从 Docker Hub 中拉取 Ubuntu 映像。

![拉取镜像](img/431911319334e6128384ba290aa666cc.png)

下一步是使用以下**运行**命令运行 Docker 映像 -

```
docker run –it ubuntu /bin/bash 

```

您会注意到该命令与 Linux 中的命令相同。

![相同的命令](img/4df97aa2601c955b63aa4268cafe089d.png)

## 风筝学

这相当于 Windows 上 Docker 的 GUI。要打开此 GUI，请转到任务栏并在 Docker 图标上右键单击并选择打开 Kitematic。

![风筝学](img/94989ead0387c14534d200952710c7d7.png)

它将提示您下载 Kitematic GUI。下载后，只需解压内容即可。将有一个名为**Kitematic.exe**的文件。双击该exe文件打开GUI界面。

然后您将被要求登录 Docker Hub，通过 GUI 进入。只需输入所需的用户名和密码，然后单击登录按钮。

![连接到 Docker Hub](img/aa4fc4b8d5405bae2b7bc1828bff0bb8.png)

登录后，您将能够在界面左侧看到系统上下载的所有图像。

![图片已下载](img/5f77b73e8ff76301272e797c325edcc4.png)

在右侧，您将找到 Docker Hub 上可用的所有映像。

我们通过一个例子来了解如何使用 Kitematic 从 Docker Hub 下载 Node 镜像。

**步骤 1** - 在搜索条件中输入节点关键字。

![节点关键字](img/bea2ac034b572ac54b5a04eb20417264.png)

**步骤 2** - 单击官方节点映像上的**创建按钮。**然后您将看到正在下载的图像。

![创建按钮](img/acbb73bfb5402a7185e8820435a9be9b.png)

下载镜像后，它将开始运行 Node 容器。

![节点容器](img/112e1234d631a911353d06282983a627.png)

**步骤 3** - 如果转到**设置**选项卡，您可以深入查看更多设置选项，如下所示。

*   **常规设置**- 在此选项卡中，您可以命名容器、更改路径设置和删除容器。

![常规设置](img/88952981917cde1fc4647492e06213ba.png)

*   **端口**- 在这里您可以看到不同的端口映射。如果需要，您可以创建自己的端口映射。

![港口](img/d309cc0c963f31e590ebddd5e26d30ab.png)

*   **卷**- 在这里您可以看到不同的卷映射。

![卷](img/a35f11a93cf7378a20a74b1d031db37c.png)

*   **高级**- 它包含容器的高级设置。

![先进的](img/3cd745bc6d82c8bf0649b6df57d65a9a.png)