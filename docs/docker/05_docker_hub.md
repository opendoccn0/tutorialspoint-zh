# Docker-集线器

* * *

Docker Hub 是一个云上的注册服务，允许您下载其他社区构建的 Docker 镜像。您还可以将自己的 Docker 构建镜像上传到 Docker hub。在本章中，我们将了解如何从 Docker hub 下载和使用 Jenkins Docker 镜像。

Docker hub 的官方网站是 - [https://www.docker.com/community-edition#/add_ons](https://www.docker.com/community-edition#/add_ons)

**步骤 1** - 首先您需要在 Docker hub 上进行简单的注册。

![Docker Hub 新加坡](img/0e20da9236105d149c8fbe6c862bc927.png)

**步骤 2** - 注册后，您将登录 Docker Hub。

![登录 Docker Hub](img/ac047d60b4bfb305fc4420b0fed23331.png)

**步骤 3** - 接下来，让我们浏览并找到 Jenkins 映像。

![Jenkins图像](img/49b48c61fb1015c52b0a7b0c22d5b8e2.png)

**步骤 4** - 如果您在同一页面上向下滚动，您可以看到 Docker **pull**命令。这将用于将 Jenkins 映像下载到本地 Ubuntu 服务器上。

![拉命令](img/693d2c3c28eba17f7afc504f3f342501.png)

**步骤 5** - 现在，转到 Ubuntu 服务器并运行以下命令 -

```
sudo docker pull jenkins 

```

![Ubuntu服务器](img/1a39df4b3f898009c5f9dcd11b6fa03c.png)

要运行 Jenkins，您需要运行以下命令 -

```
sudo docker run -p 8080:8080 -p 50000:50000 jenkins 

```

**关于上述sudo**命令，请注意以下几点-

*   我们使用**sudo**命令来确保它以 root 访问权限运行。

*   这里，**jenkins**是我们想要从 Docker hub 下载并安装在 Ubuntu 机器上的镜像的名称。

*   **-p**用于将内部 Docker 镜像的端口号映射到我们的主 Ubuntu 服务器，以便我们可以相应地访问容器。

![须藤命令](img/2775b476f523dd71538371ef96a4a2fd.png)

然后，Jenkins 将作为容器在 Ubuntu 计算机上成功运行。