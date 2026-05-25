# Docker-撰写

* * *

**Docker Compose**用于将多个容器作为单个服务运行。例如，假设您有一个需要 NGNIX 和 MySQL 的应用程序，您可以创建一个文件来将这两个容器作为服务启动，而无需单独启动每个容器。

在本章中，我们将了解如何开始使用 Docker Compose。然后，我们将了解如何使用 Docker Compose 启动并运行包含 MySQL 和 NGNIX 的简单服务。

## Docker Compose ─ 安装

需要执行以下步骤才能启动并运行 Docker Compose。

**步骤 1** -使用以下命令从**github**下载必要的文件-

```
curl -L "https://github.com/docker/compose/releases/download/1.10.0-rc2/dockercompose
   -$(uname -s) -$(uname -m)" -o /home/demo/docker-compose

```

上述命令将下载最新版本的 Docker Compose，在撰写本文时为**1.10.0-rc2**。然后它会将其存储在目录**/home/demo/**中。

![Docker 组合](img/006129c9b972026b2e60f7ea630df4d9.png)

**步骤 2** - 接下来，我们需要使用以下命令为下载的 Docker Compose 文件提供**执行权限-**

```
chmod +x /home/demo/docker-compose

```

![执行权限](img/c529c61d13665dc8fdc39582ec16833b.png)

然后我们可以使用以下命令来查看**compose** 版本。

### 句法

```
docker-compose version 

```

### 参数

*   **version** - 用于指定我们想要**Docker Compose**版本的详细信息。

### 输出

将显示 Docker Compose 的版本详细信息。

### 例子

以下示例展示了如何获取**docker-compose**版本。

```
sudo ./docker-compose -version 

```

### 输出

然后您将得到以下输出 -

![Docker Compose 安装](img/83f47a8b6d4872a98340603f4be7856f.png)

## 创建您的第一个 Docker-Compose 文件

现在让我们继续创建我们的第一个 Docker Compose 文件。所有 Docker Compose 文件都是 YAML 文件。您可以使用 vim 编辑器创建一个。因此，执行以下命令来创建**撰写**文件 -

```
sudo vim docker-compose.yml 

```

![撰写文件](img/28e05fd3686708e4957b865148a95cf9.png)

让我们仔细看看这个文件的各种细节 -

*   database和**web****关键字**用于定义两个单独的服务。一个将运行我们的**mysql**数据库，另一个将是我们的**nginx** Web 服务器。

*   image关键字用于为我们的**mysql****和****nginx**容器指定来自**dockerhub**的镜像

*****   对于数据库，我们使用 ports 关键字来提及需要为**mysql**公开的端口。

    *   然后，我们还指定运行**mysql**所需的**mysql**环境变量。**** 

 ******现在让我们使用以下命令运行 Docker Compose 文件 -

```
sudo ./docker-compose up 

```

此命令将获取本地目录中的**docker-compose.yml**文件并开始构建容器。

![Docker 编写 YML](img/b6db6479bbdf5f2ca53990ae55d1bbc2.png)

执行后，所有图像将开始下载，容器将自动启动。

![开始下载](img/0154160fe6e4345cef38fe5d6d05f0e9.png)

当您执行**docker ps**时，您可以看到容器确实已启动并正在运行。

![Docker 组合容器](img/7952096be4498839b0addaadbf8c292e.png)******