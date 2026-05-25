# Docker - Kubernetes 的工作

* * *

在本章中，我们将了解如何通过**kubeadm安装****Kubenetes**。这是一个有助于安装 Kubernetes 的工具。让我们一步步学习如何安装 Kubernetes。

 ****步骤 1** - 确保您正在使用的**Ubuntu 服务器版本是****16.04**。

**步骤 2** - 确保生成可用于**ssh登录的****ssh**密钥。您可以使用以下命令来执行此操作。

 **```
ssh-keygen 

```

**这将在您的主文件夹**中生成一个密钥，如下所示。

![主文件夹](img/f5c2765f5d47d9bb2dd8268706ec1982.png)

**步骤 3** - 接下来，根据您拥有的 Ubuntu 版本，您需要将相关站点添加到**apt 包管理器**的**docker.list**中，以便它能够从**kubernetes站点检测****Kubernetes 包**并下载他们相应地。

 ******我们可以使用以下命令来完成此操作。

```
curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | apt-key add -  
echo "deb http://apt.kubernetes.io/ kubernetes-xenial main” | sudo tee /etc/apt/sources.list.d/docker.list

```

**步骤 4** - 然后我们发布 apt-get 更新以确保所有软件包都下载到 Ubuntu 服务器上。

![发布 APT 获取更新](img/575c324651db17d301ca9f5a712da507.png)

**步骤 5** - 按照前面章节中的详细信息安装 Docker 软件包。

**步骤 6** - 现在是时候通过安装以下软件包来安装**kubernetes -**

```
apt-get install –y kubelet kubeadm kubectl kubernetes-cni

```

![安装 Kubenetes](img/c9d9fe7908a2e538079b8f573d57bb23.png)

![Docker 包](img/ec82b99a0d450c295193986195a7489d.png)

**步骤 7** -下载所有**kubernetes软件包后，就可以使用以下命令启动 kubernetes 控制器 -**

```
kubeadm init 

```

![kubernetes 软件包](img/afe8ecc10bc7955d7bc16c854f1a5648.png)

完成后，您将收到一条成功消息，表明主节点已启动并正在运行，节点现在可以加入集群。**********