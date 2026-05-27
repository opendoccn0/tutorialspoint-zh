# Ubuntu-Docker

**Docker**是一种容器服务，允许人们在主机操作系统上作为容器运行应用程序甚至操作系统。**容器**是一项令人兴奋的新技术，在过去几年中不断发展，并被许多关键组织采用。

Docker 是一家为应用程序开发这些特殊容器的公司。Docker 的官方网站是[https://www.docker.com/](https://www.docker.com/)。

![Docker 官方网站](img/8a4a3881b5e819a08ff13d837e1f85ce.png)

作为练习，我们在 Ubuntu 系统上安装 CentOS 容器。CentOS 是 Red Hat 推出的基于 Linux 的操作系统。因此，我们将在 Ubuntu 之上运行 CentOS 系统。以下是实现此目的的步骤。

## 步骤 1 - 在 Ubuntu 服务器上安装 Docker

第一步是在 Ubuntu 服务器上安装 Docker 应用程序。因此，在 Ubuntu 测试服务器上，运行以下命令以确保操作系统更新到位。

```
sudo apt-get update
```

![安装 Docker](img/6ecc2e0fb4ce22704c177e307a5c22ff.png)

## 步骤 2 - 安装 Docker

处理完所有更新后，发出以下命令来安装 Docker。

```
sudo apt-get install -y docker.io
```

![已安装 Docker](img/52cf4d3d70fc07effb8ffc7b02978e4f.png)

## 步骤 3 - 验证 Docker 进程

安装 Docker 软件包后，我们应该收到一条输出消息，表明 Docker 进程已启动并正在运行。Docker 进程称为 Docker 引擎或 Docker 守护进程。

## 步骤 4 - 查看 Docker 版本

要查看正在运行的 Docker 版本，请发出 `docker info` 命令。

![Docker版本](img/d6e0123b2122aa8e6ca8844de5b1c0b8.png)

## 步骤 5 - 准备安装 CentOS 映像

下一步是在 Ubuntu 上安装我们的 CentOS 映像。Docker 有一个名为 Docker hub 的特殊站点，用于存储 Docker 的预构建镜像。该网站的链接是[https://hub.docker.com/](https://hub.docker.com/)。

## 步骤 6 - 登录 Docker Hub

进行快速简单的登录过程，以便能够登录站点并查看所有可用的 Docker 映像。

![Docker 镜像](img/f2e1e86694e66d637a287f74b107721e.png)

## 步骤 7 - 浏览可用镜像

登录后，单击“浏览”按钮查看所有可用的 Docker 映像。

![单击“探索”](img/60d8b515860136d61583b4355c12557e.png)

需要注意的两个要点是：

*   Docker **pull** 命令。这是在 Linux 机器上安装 Docker 映像的命令。
*   各个 CentOS 版本的 Docker **详细信息**。

![可用的 Docker 镜像](img/a76837b7c231279c3068e6f7f8136aa5.png)

## 步骤 8 - 拉取 CentOS 镜像

在 Ubuntu 机器上，运行命令。

```
sudo docker pull centos:latest
```

开始下载 Docker 组件，下载 CentOS Docker。Docker 镜像的名称是 `centos:latest`，这意味着我们拥有 CentOS 的最新 Docker 镜像。

## 步骤 9 - 查看已安装的镜像

要查看所有已安装的 Docker 映像，请发出命令。

```
sudo docker images
```

在下面的屏幕截图中，我们可以看到 Docker 映像的大小仅为 196.8 MB，这是现在在 Ubuntu 系统上运行的 CentOS 的子集。

![Docker 镜像大小](img/16bbd66d69f2106fb06314bd16d4242c.png)

## 步骤 10 - 启动 CentOS 容器

要启动 CentOS，我们需要向操作系统发出命令来启动线程。我们可以通过运行以下命令来完成此操作。

```
sudo docker run -it centos /bin/bash
```

上面的命令执行以下操作：

*   运行 CentOS Docker 镜像。
*   使用 `-it` 选项以交互模式运行映像。
*   运行 `/bin/bash` 命令作为初始进程。