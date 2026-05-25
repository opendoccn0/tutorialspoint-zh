# Docker-文件

* * *

**在前面的章节中，我们已经看到了各种镜像文件，例如从Docker hub**下载的 Centos，您可以从中启动容器。下面再次显示一个示例。

![Docker 文件](img/c2f695353c677e44db583aeaf6fedd52.png)

如果我们使用 Docker **images**命令，我们可以看到系统中现有的镜像。从上面的截图中，我们可以看到有两个镜像：**centos**和**nsenter**。

但是 Docker 还使您能够创建自己的 Docker 映像，并且可以在**Docker Files**的帮助下完成。Docker 文件是一个简单的文本文件，其中包含有关如何构建映像的说明。

以下步骤说明了如何创建 Docker 文件。

**步骤 1** - 创建一个名为**Docker File 的**文件并使用**vim**对其进行编辑。请注意，文件名必须是“Dockerfile”，其中“D”大写。

![编辑 Vim](img/8abb3938fdf592a0494ebb77ac2a3f9f.png)

**步骤 2** - 使用以下说明构建 Docker 文件。

```
#This is a sample Image 
FROM ubuntu 
MAINTAINER demousr@gmail.com 

RUN apt-get update 
RUN apt-get install –y nginx 
CMD [“echo”,”Image created”] 

```

关于上述文件需要注意以下几点 -

*   第一行“#This is a Sample Image”是一条注释。您可以借助**#**命令向 Docker 文件添加注释

*   下一行必须以**FROM**关键字开头。它告诉 docker，您想要从哪个基础镜像中构建镜像。**在我们的示例中，我们从ubuntu**映像创建一个映像。

*   下一个命令是维护这个形象的人。您可以在此处指定**MAINTAINER**关键字并仅提及电子邮件 ID。

*   **RUN**命令用于针对映像运行指令。在我们的例子中，我们首先更新 Ubuntu 系统，然后在**ubuntu**映像上安装 nginx 服务器。

*   最后一个命令用于向用户显示一条消息。

**步骤 3** - 保存文件。在下一章中，我们将讨论如何构建图像。

![建立形象](img/ee3c603b97d270c11049f6d3769f5d0e.png)