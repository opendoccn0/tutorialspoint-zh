# Docker - 私有注册表

* * *

您可能需要拥有自己的私有存储库。您可能不想在 Docker Hub 上托管存储库。为此，Docker 本身就有一个存储库容器。让我们看看如何下载并使用注册表容器。

**步骤 1** - 使用 Docker **run**命令下载私有注册表。这可以使用以下命令来完成。

```
sudo docker run –d –p 5000:5000 –-name registry registry:2

```

关于上述命令需要注意以下几点 -

*   **Registry**是 Docker 管理的容器，可用于托管私有存储库。

*   容器公开的端口号是 5000。因此，使用**–p 命令**，我们将相同的端口号映射到本地主机上的 5000 端口号。

*   我们只是将注册表容器标记为“2”，以在 Docker 主机上区分它。

*   **–d**选项用于以分离模式运行容器。这样容器就可以在后台运行

![分离模式](img/9d0d30bdcabe8b45598ddc192f701e6b.png)

**步骤 2** - 让我们执行**docker ps**来查看注册表容器确实正在运行。

![码头工人PS](img/64b4b110b60f1c1ca388462e57c81da2.png)

我们现在已经确认注册表容器确实正在运行。

**步骤 3** - 现在让我们标记我们现有的图像之一，以便我们可以将其推送到我们的本地存储库。在我们的示例中，由于我们在本地有可用的**centos**映像，因此我们将其标记到我们的私有存储库并添加标记名称**centos**。

```
sudo docker tag 67591570dd29 localhost:5000/centos 

```

关于上述命令需要注意以下几点 -

*   **67591570dd29指的是****centos**镜像的镜像 ID 。

*   **localhost:5000**是我们的私有存储库的位置。

*   我们在私有存储库中将存储库名称标记为**centos 。**

![私有存储库](img/ed1b583dcfead97fd25c07ab7a6d5716.png)

**步骤 4** - 现在让我们使用 Docker **Push**命令将存储库推送到我们的私有存储库。

```
sudo docker push localhost:5000/centos 

```

在这里，我们将**centos映像推送到托管在****localhost:5000 的**私有存储库。

![本地主机](img/676a17221e6de14eb173dfe2464150aa.png)

**步骤 5** - 现在让我们使用**docker rmi命令删除****centos**的本地映像。然后我们可以从我们的私有存储库下载所需的**centos镜像。**

 ****```
sudo docker rmi centos:latest 
sudo docker rmi 67591570dd29

```

![Docker RMI 命令](img/13b9c14e2fe5efeef1553bcaee936341.png)

**步骤 6** - 现在我们的本地计算机上没有任何**centos**映像，我们现在可以使用以下 Docker **pull**命令从我们的私有存储库中拉取**centos映像。**

```
sudo docker pull localhost:5000/centos

```

在这里，我们将**centos镜像拉取到****localhost:5000**托管的私有存储库。

![拉取 Centos 镜像](img/8563c7808e47996ce09d4601bce35736.png)

如果您现在在系统上看到这些映像，您也会看到**centos**映像。****