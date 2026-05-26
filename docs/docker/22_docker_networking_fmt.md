# Docker - 网络

Docker 负责网络方面的工作，以便容器可以与其他容器以及 Docker 主机进行通信。如果您在 Docker 主机上执行`` `ifconfig` ``，您将看到 Docker 以太网适配器。当 Docker 安装在 Docker 主机上时，会创建此适配器。

![IF配置](img/5f6f08e10a50dec3c325f4dc7e2cae98.png)

这是 Docker 主机和 Linux 主机之间的桥梁。现在让我们看看 Docker 中与网络相关的一些命令。

## 列出所有 Docker 网络

该命令可用于列出主机上与 Docker 关联的所有网络。

### 句法

```bash
docker network ls
```

### 选项

没有任何

### 返回值

该命令将输出 Docker 主机上的所有网络。

### 例子

```bash
sudo docker network ls
```

### 输出

上述命令的输出如下所示

![码头网络](img/5ff05e033dc8b4867823087d28f117e7.png)

## 检查 Docker 网络

如果您想查看与 Docker 关联的网络的更多详细信息，可以使用 Docker `` `网络检查` ``命令。

### 句法

```bash
docker network inspect networkname
```

### 选项

*   `` `networkname` `` - 这是您需要检查的网络的名称。

### 返回值

该命令将输出有关网络的所有详细信息。

### 例子

```bash
sudo docker network inspect bridge
```

### 输出

上述命令的输出如下所示 -

![检查 Docker 网络](img/102a8e83c939659788d2d5c62bb048d6.png)

现在让我们运行一个容器，看看再次检查网络时会发生什么。让我们使用以下命令启动 Ubuntu 容器 -

```bash
sudo docker run –it ubuntu:latest /bin/bash
```

![在网络中运行容器](img/0f700e19b547a03f450aa0583d35b7f1.png)

现在，如果我们通过以下命令检查网络名称，您将看到容器已连接到网桥。

```bash
sudo docker network inspect bridge
```

![附在桥上的集装箱](img/87a459f63a3f07f2810b08f98997a111.png)

## 创建您自己的新网络

在启动容器之前，可以在 Docker 中创建一个网络。这可以通过以下命令来完成 -

### 句法

```bash
docker network create –-driver drivername name
```

### 选项

*   `` `drivername` `` - 这是用于网络驱动程序的名称。
*   `` `name` `` - 这是给网络的名称。

### 返回值

该命令将输出新网络的长 ID。

### 例子

```bash
sudo docker network create –-driver bridge new_nw
```

### 输出

上述命令的输出如下所示 -

![长ID](img/92717f198d99d99cfc06c316eebf4faf.png)

现在，您可以在启动容器时附加新网络。因此，让我们使用以下命令启动 Ubuntu 容器 -

```bash
sudo docker run –it –network=new_nw ubuntu:latest /bin/bash
```

![新网络](img/18e0700c51f6c3f3c991084c1d3b05c6.png)

现在，当您通过以下命令检查网络时，您将看到连接到网络的容器。

```bash
sudo docker network inspect new_nw
```

![新西北](img/28bd82cd6052d792279875c313ba42cb.png)