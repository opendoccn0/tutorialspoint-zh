# Docker - 管理端口

* * *

在 Docker 中，容器本身可以让应用程序在端口上运行。当运行容器时，如果想通过端口号访问容器中的应用程序，需要将容器的端口号映射到Docker主机的端口号。让我们看一个如何实现这一目标的示例。

在我们的示例中，我们将从 Docker Hub 下载 Jenkins 容器。然后，我们将 Jenkins 端口号映射到 Docker 主机上的端口号。

**步骤 1** - 首先，您需要在 Docker Hub 上进行简单的注册。

![简单唱起来](img/3c0cdc95961250bfb0c5fadaf0603197.png)

**步骤 2** - 注册后，您将登录 Docker Hub。

![已记录的 Docker Hub](img/88b43eb66b52a066774b3c76beec9a47.png)

**步骤 3** - 接下来，让我们浏览并找到 Jenkins 映像。

![运行命令](img/23b22b11543d51e94e922d5192b577f2.png)

**步骤 4** - 如果您在同一页面上向下滚动，您可以看到 Docker **pull**命令。这将用于将 Jenkins 映像下载到本地 Ubuntu 服务器上。

![本地 Ubuntu 服务器](img/3d8cbd41dd996e3936abd77779f08425.png)

**第 5 步**- 现在转到 Ubuntu 服务器并运行命令 -

```
sudo docker pull jenkins 

```

![检查图像](img/49317ca5b5db131f9a3441bacf3671d8.png)

**步骤 6** - 要了解容器公开哪些端口，您应该使用 Docker**检查命令**来检查映像。

现在让我们了解有关此**检查**命令的更多信息。

## 码头工人检查

此方法允许返回有关容器或图像的低级信息。

### 句法

```
docker inspect Container/Image 

```

### 选项

*   **Container/Image** - 要检查的容器或图像

### 返回值

JSON 格式的镜像或容器的底层信息。

### 例子

```
sudo docker inspect jenkins 

```

### 输出

![Docker 检查输出](img/f335887a251fb5bd1bede8d18d942e07.png)

**检查**命令的输出提供 JSON 输出。如果我们观察输出，我们可以看到有一个“ExposePorts”部分，并看到提到了两个端口。一个是8080的**数据端口**，一个是50000的**控制端口**。

要运行 Jenkins 并映射端口，您需要更改 Docker**运行**命令并添加指定端口映射的“p”选项。因此，您需要运行以下命令 -

```
sudo docker run -p 8080:8080 -p 50000:50000 jenkins 

```

端口号映射的左侧是要映射到的 Docker 主机端口，右侧是 Docker 容器端口号。

当您打开浏览器并导航到端口 8080 上的 Docker 主机时，您将看到 Jenkins 已启动并正在运行。

![解锁Jenkins](img/69bbc4ccc991d89abf77393212497c13.png)