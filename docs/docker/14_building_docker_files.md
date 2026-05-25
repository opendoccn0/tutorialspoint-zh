# Docker - 构建文件

* * *

我们在上一章中创建了 Docker 文件。现在是时候构建 Docker 文件了。Docker 文件可以使用以下命令构建 -

```
docker build 

```

让我们详细了解一下这个命令。

## 码头工人构建

该方法允许用户构建自己的 Docker 镜像。

### 句法

```
docker build  -t ImageName:TagName dir

```

### 选项

*   **-t** - 是为图像添加一个标签

*   **ImageName** - 这是您要为图像指定的名称。

*   **TagName** - 这是您要为图像添加的标签。

*   **Dir** - Docker 文件所在的目录。

### 返回值

没有任何

### 例子

```
sudo docker build –t myimage:0.1\. 

```

在这里，**myimage**是我们为图像指定的名称，**0.1**是我们为图像指定的标签号。

由于 Docker 文件位于当前工作目录中，因此我们使用“.”。在命令末尾表示当前工作目录。

### 输出

从输出中，您首先会看到将从 Docker Hub 下载 Ubuntu 映像，因为计算机本地没有可用的映像。

![没有图像](img/be6f2a3536d160e8e61307b3228edeb9.png)

最后，当构建完成时，所有必要的命令都将在映像上运行。

![命令在图像上运行](img/1643e2e57b7659e48627f47867e8fb83.png)

然后您将看到成功构建的消息和新镜像的 ID。当您运行 Docker **images 命令**时，您将能够看到新镜像。

![内置消息和 ID](img/d90f02ac0189d53ae5af90ca0e610b55.png)

您现在可以从新镜像构建容器。