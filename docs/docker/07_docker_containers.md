# Docker-容器

* * *

容器是可以使用 Docker run 命令运行的 Docker 映像的实例。Docker 的基本目的是运行容器。让我们讨论如何使用容器。

## 运行容器

容器的运行是通过 Docker **run**命令进行管理的。要以交互模式运行容器，首先启动 Docker 容器。

```
sudo docker run –it centos /bin/bash 

```

然后按 Crtl+p，您将返回到操作系统 shell。

![集装箱](img/768780ffc65eab067d78a872dbde3a34.png)

然后您将在 Ubuntu 服务器上的 CentOS 系统实例中运行。

## 集装箱清单

**人们可以通过docker ps**命令列出机器上的所有容器。该命令用于返回当前正在运行的容器。

```
docker ps

```

### 句法

```
docker ps 

```

### 选项

没有任何

### 返回值

输出将显示当前正在运行的容器。

### 例子

```
sudo docker ps

```

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![集装箱清单](img/27f5c5941b4abf3395f79f7c881485a4.png)

**让我们看看docker ps**命令的更多变体。

## docker ps -a

该命令用于列出系统上的所有容器

### 句法

```
docker ps -a 

```

### 选项

*   **─a** - 它告诉**docker ps**命令列出系统上的所有容器。

### 返回值

输出将显示所有容器。

### 例子

```
sudo docker ps -a 

```

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![码头工人PSA](img/51e1dc61b7ec9f0ab97fd07f075670df.png)

## 码头工人历史

使用此命令，您可以查看通过容器使用映像运行的所有命令。

### 句法

```
docker history ImageID 

```

### 选项

*   **ImageID** - 这是您想要查看针对其运行的所有命令的图像 ID。

### 返回值

输出将显示针对该映像运行的所有命令。

### 例子

```
sudo docker history centos

```

**上面的命令将显示针对centos**映像运行的所有命令。

### 输出

当我们运行上面的命令时，它将产生以下结果 -

![Docker 的历史](img/a1656659e30ac9208fc7c84ecd6ff496.png)