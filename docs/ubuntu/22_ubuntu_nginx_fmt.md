# Ubuntu-Nginx

* * *

## 安装Nginx

Nginx 是一个比 Apache 轻得多的 Web 服务器。这种网络服务器近年来变得非常流行。Apache Web 服务器的配置和使用可能相当复杂。然而，Nginx 更简单。本章将重点介绍如何安装这个轻型 Web 服务器。

要安装 Nginx，请执行以下步骤 -

**步骤 1** - 在 Ubuntu 桌面上打开命令终端并运行以下命令。

```
sudo apt-get update
```

这首先确保操作系统上的所有软件包都是最新的。

![操作系统包](img/346f274702c007c245146d1239b5004b.png)

**步骤 2** - 接下来输入以下命令来安装 nginx 服务器。

```
sudo apt-get install nginx
```

![输入命令](img/5fa14aead32ce3415e5e6b88e816f549.png)

**步骤 3** - 完成后，如果我们运行 `ps –ef | grep nginx`，我们可以看到Web服务器的进程处于运行状态。

![运行状态](img/e9cff886089f74ed6484451a56de2651.png)

现在，我们在 Ubuntu 上将 nginx 作为 Web 服务器运行。