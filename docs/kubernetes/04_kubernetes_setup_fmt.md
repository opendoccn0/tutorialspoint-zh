# Kubernetes - 设置

在设置 Kubernetes 之前设置虚拟数据中心 (vDC) 非常重要。这可以被视为一组机器，它们可以通过网络相互通信。对于实践方法，如果您没有设置物理或云基础设施，则可以在`` `PROFITBRICKS上设置 vDC。` ``

在任何云上完成 IaaS 设置后，您需要配置`` `Master` ``和`` `Node` ``。

**注意** - 显示的是 Ubuntu 机器的设置。也可以在其他 Linux 机器上进行同样的设置。

## 先决条件

### 安装 Docker

Kubernetes 的所有实例都需要 Docker。以下是安装 Docker 的步骤。

**步骤 1** - 使用 root 用户帐户登录到计算机。

**步骤 2** - 更新包信息。确保 apt 软件包正在运行。

**步骤 3** - 运行以下命令。

```bash
$ sudo apt-get update
$ sudo apt-get install apt-transport-https ca-certificates
```

**步骤 4** - 添加新的 GPG 密钥。

```bash
$ sudo apt-key adv \
   --keyserver hkp://ha.pool.sks-keyservers.net:80 \
   --recv-keys 58118E89F3A912897C070ADBF76221572C52609D
$ echo "deb https://apt.dockerproject.org/repo ubuntu-trusty main" | sudo tee /etc/apt/sources.list.d/docker.list
```

**步骤 5** - 更新 API 包映像。

```bash
$ sudo apt-get update
```

完成上述所有任务后，就可以开始实际安装 Docker 引擎了。不过，在此之前您需要验证您使用的内核版本是否正确。

## 安装 Docker 引擎

运行以下命令安装 Docker 引擎。

**步骤 1** - 登录到计算机。

**步骤 2** - 更新包索引。

```bash
$ sudo apt-get update
```

**步骤 3** - 使用以下命令安装 Docker 引擎。

```bash
$ sudo apt-get install docker-engine
```

**步骤 4** - 启动 Docker 守护进程。

```bash
$ sudo apt-get install docker-engine
```

**步骤 5** - 要确定 Docker 是否已安装，请使用以下命令。

```bash
$ sudo docker run hello-world
```

## 安装 etcd 2.0

这需要安装在 Kubernetes Master Machine 上。要安装它，请运行以下命令。

```bash
$ curl -L https://github.com/coreos/etcd/releases/download/v2.0.0/etcd-v2.0.0-linux-amd64.tar.gz -o etcd-v2.0.0-linux-amd64.tar.gz ->1
$ tar xzvf etcd-v2.0.0-linux-amd64.tar.gz ------>2
$ cd etcd-v2.0.0-linux-amd64 ------------>3
$ mkdir /opt/bin ------------->4
$ cp etcd* /opt/bin ----------->5
```

在上面的命令集中 -

*   首先，我们下载`` `etcd` ``。使用指定的名称保存它。
*   然后，我们必须解压 tar 包。
*   我们创建一个目录。在 `` `/opt` `` 名为 `` `bin` `` 内。
*   将提取的文件复制到目标位置。

现在我们已经准备好构建 Kubernetes。我们需要在集群中的所有机器上安装 Kubernetes。

```bash
$ git clone https://github.com/GoogleCloudPlatform/kubernetes.git
$ cd kubernetes
$ make release
```

上面的命令将在 `` `kubernetes` `` 文件夹的根目录中创建一个`` `_output` ``目录。接下来，我们可以将该目录解压到我们选择的任何目录 `` `/opt/bin` `` 等目录中。

接下来是网络部分，我们需要实际开始设置 Kubernetes 主节点和节点。为了做到这一点，我们将在主机文件中创建一个条目，这可以在节点机器上完成。

```bash
$ echo "<IP address of master machine> kube-master < IP address of Node Machine>" >> /etc/hosts
```

以下是上述命令的输出。

![输出](img/118067f7e2aa88a9c3325f58c5889ee4.png)

现在，我们开始在 Kubernetes Master 上进行实际配置。

首先，我们将开始将所有配置文件复制到正确的位置。

```bash
$ cp <Current dir. location>/kube-apiserver /opt/bin/
$ cp <Current dir. location>/kube-controller-manager /opt/bin/
$ cp <Current dir. location>/kube-kube-scheduler /opt/bin/
$ cp <Current dir. location>/kubecfg /opt/bin/
$ cp <Current dir. location>/kubectl /opt/bin/
$ cp <Current dir. location>/kubernetes /opt/bin/
```

上述命令会将所有配置文件复制到所需位置。现在我们将返回到构建 Kubernetes 文件夹的同一目录。

```bash
$ cp kubernetes/cluster/ubuntu/init_conf/kube-apiserver.conf /etc/init/
$ cp kubernetes/cluster/ubuntu/init_conf/kube-controller-manager.conf /etc/init/
$ cp kubernetes/cluster/ubuntu/init_conf/kube-kube-scheduler.conf /etc/init/

$ cp kubernetes/cluster/ubuntu/initd_scripts/kube-apiserver /etc/init.d/
$ cp kubernetes/cluster/ubuntu/initd_scripts/kube-controller-manager /etc/init.d/
$ cp kubernetes/cluster/ubuntu/initd_scripts/kube-kube-scheduler /etc/init.d/

$ cp kubernetes/cluster/ubuntu/default_scripts/kubelet /etc/default/
$ cp kubernetes/cluster/ubuntu/default_scripts/kube-proxy /etc/default/
$ cp kubernetes/cluster/ubuntu/default_scripts/kubelet /etc/default/
```

下一步是更新 `` `/etc` `` 下复制的配置文件目录。

使用以下命令在 master 上配置 `` `etcd` ``。

```bash
$ ETCD_OPTS = "-listen-client-urls = http://kube-master:4001"
```

## 配置 kube-apiserver

为此，我们需要编辑之前复制的`` `/etc/default/kube-apiserver` ``文件。

```bash
$ KUBE_APISERVER_OPTS = "--address = 0.0.0.0 \
--port = 8080 \
--etcd_servers = <The path that is configured in ETCD_OPTS> \
--portal_net = 11.1.1.0/24 \
--allow_privileged = false \
--kubelet_port = < Port you want to configure> \
--v = 0"
```

## 配置 kube 控制器管理器

我们需要在`` `/etc/default/kube-controller-manager` ``中添加以下内容。

```bash
$ KUBE_CONTROLLER_MANAGER_OPTS = "--address = 0.0.0.0 \
--master = 127.0.0.1:8080 \
--machines = kube-minion \ -----> #this is the kubernatics node
--v = 0
```

接下来，在相应的文件中配置 `` `kube` `` 调度器。

```bash
$ KUBE_SCHEDULER_OPTS = "--address = 0.0.0.0 \
--master = 127.0.0.1:8080 \
--v = 0"
```

完成上述所有任务后，我们就可以继续启动 Kubernetes Master。为此，我们将重新启动 `` `Docker` ``。

```bash
$ service docker restart
```

## Kubernetes 节点配置

Kubernetes 节点将运行两个服务`` `kubelet` ``和`` `kube-proxy` ``。在继续之前，我们需要将下载的二进制文件复制到我们要配置 kubernetes 节点的所需文件夹中。

使用与我们为 kubernetes master 所做的相同方法复制文件。由于它只会运行 `` `kubelet` `` 和 `` `kube-proxy` ``，因此我们将配置它们。

```bash
$ cp <Path of the extracted file>/kubelet /opt/bin/
$ cp <Path of the extracted file>/kube-proxy /opt/bin/
$ cp <Path of the extracted file>/kubecfg /opt/bin/
$ cp <Path of the extracted file>/kubectl /opt/bin/
$ cp <Path of the extracted file>/kubernetes /opt/bin/
```

现在，我们将内容复制到适当的目录。

```bash
$ cp kubernetes/cluster/ubuntu/init_conf/kubelet.conf /etc/init/
$ cp kubernetes/cluster/ubuntu/init_conf/kube-proxy.conf /etc/init/
$ cp kubernetes/cluster/ubuntu/initd_scripts/kubelet /etc/init.d/
$ cp kubernetes/cluster/ubuntu/initd_scripts/kube-proxy /etc/init.d/
$ cp kubernetes/cluster/ubuntu/default_scripts/kubelet /etc/default/
$ cp kubernetes/cluster/ubuntu/default_scripts/kube-proxy /etc/default/
```

我们将配置`` `kubelet` ``和`` `kube-proxy` `` conf 文件。

我们将配置`` `/etc/init/kubelet.conf` ``。

```bash
$ KUBELET_OPTS = "--address = 0.0.0.0 \
--port = 10250 \
--hostname_override = kube-minion \
--etcd_servers = http://kube-master:4001 \
--enable_server = true
--v = 0"
/
```

对于 `` `kube-proxy` ``，我们将使用以下命令进行配置。

```bash
$ KUBE_PROXY_OPTS = "--etcd_servers = http://kube-master:4001 \
--v = 0"
/etc/init/kube-proxy.conf
```

最后，我们将重新启动 `` `Docker` `` 服务。

```bash
$ service docker restart
```

现在我们已经完成了配置。您可以通过运行以下命令进行检查。

```bash
$ /opt/bin/kubectl get minions
```