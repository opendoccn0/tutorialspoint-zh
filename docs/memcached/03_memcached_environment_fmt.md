# Memcached - 环境

## 在 Ubuntu 上安装 Memcached

要在 Ubuntu 上安装 Memcached，请转到终端并键入以下命令 -

```shell
$sudo apt-get update
$sudo apt-get install memcached
```

### 确认 Memcached 安装

要确认是否安装了 Memcached，您需要运行以下命令。此命令显示 Memcached 正在默认端口**11211**上运行。

```shell
$ps aux | grep memcached
```

要在不同端口上运行 Memcached 服务器，请执行下面给出的命令。此命令在 TCP 端口 11111 上启动服务器，并作为守护进程侦听 UDP 端口 11111。

```shell
$memcached -p 11111 -U 11111 -u user -d
```

您可以通过一次安装运行 Memcached 服务器的多个实例。

## Memcached Java 环境设置

要在Java程序中使用Memcached，您需要下载`[spymemcached-2.10.3.jar](https://code.google.com/archive/p/spymemcached/downloads)`并将该jar设置到类路径中。