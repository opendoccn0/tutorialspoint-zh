# Docker - 设置 NGINX

* * *

NGINX 是一种流行的轻量级 Web 应用程序，用于开发服务器端应用程序。它是一个开源 Web 服务器，可在各种操作系统上运行。由于**nginx**是一种流行的开发 Web 服务器，因此 Docker 确保了对**nginx**的支持。

**现在，我们将了解启动并运行nginx**的 Docker 容器的各个步骤。

**步骤 1** - 第一步是从 Docker Hub 中提取映像。当您登录 Docker Hub 时，您将能够搜索并看到**nginx**的镜像，如下所示。只需在搜索框中输入 nginx，然后单击搜索结果中出现的**nginx （官方）链接。**

![NGINX 官方链接](img/ad4cc429213d218c6c2479c3334f2a5c.png)

**步骤 2** - 您将在 Docker Hub 存储库的详细信息中看到**nginx**的Docker **pull命令。**

**![NGINX 的 Docker Pull 命令](img/4f5ec79d4e835c435a6a608711da24a4.png)

**步骤 3** - 在 Docker 主机上，使用如上所示的Docker **pull命令从 Docker Hub 下载最新的 nginx 映像。**

![NGINX 镜像](img/b0d8a924739fd8b60a3cd5c73471c500.png)

**步骤 4** - 现在让我们通过以下命令运行**nginx容器。**

```
sudo docker run –p 8080:80 –d nginx

```

**我们将nginx**服务器上的端口（端口 80）暴露给 Docker 主机上的端口 8080。

![NGINX服务器](img/5e616ae449794fed84aa2a91b2afad7b.png)

**运行该命令后，如果浏览到 URL http://dockerhost:8080 ，**您将获得以下输出。这表明**nginx**容器已启动并正在运行。

![NGINX 容器](img/51d556b353d928ce1cb894ce142a1e5b.png)

**步骤 5 - 让我们看另一个例子，我们可以在****ngnix**容器中托管一个简单的网页。在我们的示例中，我们将创建一个简单的**HelloWorld.html**文件并将其托管在我们的**nginx**容器中。

我们首先创建一个名为**HelloWorld.html的 HTML 文件**

![HTML 文件](img/682b904c57971a47c747cc8ea91475c7.png)

让我们在 HTML 文件中添加一行简单的 Hello World。

![简单的线条你好世界](img/49e821ef383605589e2a1284c833b725.png)

然后让我们运行以下 Docker 命令。

```
sudo docker run –p 8080:80 –v 
   “$PWD”:/usr/share/nginx/html:ro –d nginx 

```

关于上述命令需要注意以下几点 -

*   **我们将nginx**服务器上的端口（端口 80）暴露给 Docker 主机上的端口 8080。

*   接下来，我们将容器上的卷**/usr/share/nginx/html**附加到我们当前的工作目录。这是我们的 HelloWorld.html 文件存储的位置。

![工作目录](img/e3bbe65d1f07422e99bd14dc3480a3c7.png)

现在，如果我们浏览到 URL **http://dockerhost:8080/HelloWorld.html，**我们将得到预期的以下输出 -

![预期输出](img/de4bb0b9fe25ebc92b6704ac1257e52d.png)**