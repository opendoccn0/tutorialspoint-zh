# SaltStack - 远程执行

***

Salt的核心概念之一是远程执行。Salt可以在几秒钟内跨数千个系统执行命令。Salt使用自己的命令来执行此功能。现在让我们了解本章中用于远程执行的不同Salt命令。

## 盐命令

Salt命令使Salt master能够与一个或多个`Salt minions`进行通信。基本语法如下：

```
salt '<target>' <module.function> [arguments]
```

上述命令语法由以下三个主要部分组成。

*   `target` - 它确定命令应用哪些系统。

*   `module.function` - 这是一个命令。命令由模块和函数组成。

*   `参数` - 调用函数所需的附加数据。

让我们详细了解每个组件。

## 什么是目标组件？

Target是一个组件，它允许你过滤minions（托管系统）来运行该功能。下面定义了使用目标组件的简单命令。

```
salt '*' test.ping
```

它将产生以下输出：

```
minion2:
   True
minion1:
   True
```

这里，目标`"*"`代表所有受管系统。这里的`test`是一个模块，而`ping`是一个函数。这用于测试远程系统中的ping服务。我们将在后续章节中了解不同的模块及其功能。

### 使用 ID 的目标（minion）

您可以使用目标中的`id`向特定Minion发送命令。您可以使用`minion id`替换它，而不是使用`'*'`。它的定义如下。

```
salt 'minion1' test.ping
```

它将产生以下输出：

```
minion1:
   True
```

### 使用正则表达式的目标

可以通过特定的正则表达式过滤目标。它的定义如下。

```
salt -E 'minion[0-9]' test.ping
```

它将产生以下输出：

```
minion2:
   True
minion1:
   True
```

### 使用列表的目标

可以在列表中明确指定目标。它在以下代码块中定义。

```
salt -L 'minion1,minion2' test.ping
```

它将产生以下输出：

```
minion2:
   True
minion1:
   True
```

### 按条件划分的目标

目标可以组合在一个命令中，如下面的代码块所示。

```
salt -C 'G@os:Ubuntu and minion* or S@192.168.50.*' test.ping
```

它将产生以下输出：

```
minion1:
   True
minion2:
   True
```

## 模块和函数（module.function）

Salt可以执行shell命令；同时在其所有托管系统中更新软件包和分发文件等。Salt使用模块来执行这些操作。Salt具有适用于所有可用功能的特殊模块。让我们使用本章中的一些简单示例来了解不同的Salt模块。

## 外壳命令

Salt使用`cmd.run`命令跨多个系统远程执行shell命令。`cmd`是主模块，`run`是`cmd`模块中可用的功能之一。`run`函数允许在远程系统中执行任何shell命令，如下面的代码块所示。

```
salt '*' cmd.run 'ls -l /etc'
```

它将产生以下输出：

```
minion2:
   total 868
   drwxr-xr-x 7 root root    4096 Jan 26 22:10 X11
   drwxr-xr-x 3 root root    4096 Jan 26 21:02 acpi
   -rw-r--r-- 1 root root    2981 Jan 26 20:48 adduser.conf
   -rw-r--r-- 1 root root      10 Jan 26 21:04 adjtime
   drwxr-xr-x 2 root root    4096 Jan 26 22:10 alternatives
   drwxr-xr-x 3 root root    4096 Jan 26 20:53 apm
   drwxr-xr-x 3 root root    4096 Jan 26 21:02 apparmor
   drwxr-xr-x 9 root root    4096 Jan 26 21:02 apparmor.d
   drwxr-xr-x 3 root root    4096 Jan 26 21:02 apport
   drwxr-xr-x 6 root root    4096 Jan 29 07:14 apt
   drwxr-xr-x 2 root root    4096 Jan 26 22:10 at-spi2
……………
……………
minion1:
   total 868
   drwxr-xr-x 7 root root    4096 Jan 26 22:10 X11
   drwxr-xr-x 3 root root    4096 Jan 26 21:02 acpi
   -rw-r--r-- 1 root root    2981 Jan 26 20:48 adduser.conf
   -rw-r--r-- 1 root root      10 Jan 26 21:04 adjtime
   drwxr-xr-x 2 root root    4096 Jan 26 22:10 alternatives
   drwxr-xr-x 3 root root    4096 Jan 26 20:53 apm

   drwxr-xr-x 3 root root    4096 Jan 26 21:02 apparmor
   drwxr-xr-x 9 root root    4096 Jan 26 21:02 apparmor.d
   drwxr-xr-x 3 root root    4096 Jan 26 21:02 apport
   drwxr-xr-x 6 root root    4096 Jan 29 07:09 apt
   drwxr-xr-x 2 root root    4096 Jan 26 22:10 at-spi2
   -rw-r----- 1 root daemon   144 Oct 21  2013 at.deny
   -rw-r--r-- 1 root root    2177 Apr  9  2014 bash.bashrc
   -rw-r--r-- 1 root root      45 Mar 22  2014 bash_completion
……………
……………
```

## 显示磁盘使用情况

Salt提供了一个特殊的模块`disk`来获取托管系统的完整磁盘详细信息。`disk`模块有一个`usage`函数来查询详细信息。

```
salt '*' disk.usage
```

它将产生以下输出：

```
minion1:
   ----------
   /:
      ----------
      1K-blocks:

      available:

      capacity:
         5%
      filesystem:
         /dev/sda1
      used:

   /dev:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         udev
      used:

   /run:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         tmpfs
      used:

   /run/lock:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /run/shm:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         none
      used:

   /run/user:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /sys/fs/cgroup:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /vagrant:
      ----------
      1K-blocks:

      available:

      capacity:
         17%
      filesystem:
         none
      used:

minion2:
   ----------
   /:
      ----------
      1K-blocks:

      available:

      capacity:
         5%
      filesystem:
         /dev/sda1
      used:

   /dev:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         udev
      used:

   /run:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         tmpfs
      used:

   /run/lock:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /run/shm:
      ----------
      1K-blocks:

      available:

      capacity:
         1%
      filesystem:
         none
      used:

   /run/user:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /sys/fs/cgroup:
      ----------
      1K-blocks:

      available:

      capacity:
         0%
      filesystem:
         none
      used:

   /vagrant:
      ----------
      1K-blocks:

      available:

      capacity:
         17%
      filesystem:
         none
      used:
```

## 网络接口

Salt提供了一个单独的模块、网络和功能，模块内部有接口来查询受管系统的网络接口信息。

```
salt '*' network.interfaces
```

它将产生以下`输出`-

```
minion1:
   ----------
   eth0:
      ----------
      hwaddr:
         08:00:27:04:3e:28
      inet:
         |_
            ----------
            address:
               10.0.2.15
            broadcast:
               10.0.2.255
            label:
               eth0
            netmask:
               255.255.255.0
      inet6:
         |_
            ----------
            address:
               fe80::a00:27ff:fe04:3e28
            prefixlen:

            scope:
               link
      up:
         True
   eth1:
      ----------
      hwaddr:
         08:00:27:34:10:52
      inet:
         |_
            ----------
            address:
               192.168.50.11
            broadcast:
               192.168.50.255
            label:
               eth1
            netmask:
               255.255.255.0
      inet6:
         |_
            ----------
            address:
               fe80::a00:27ff:fe34:1052
            prefixlen:

            scope:
               link
      up:
         True
   lo:
      ----------
      hwaddr:
         00:00:00:00:00:00
      inet:
         |_
            ----------
            address:
               127.0.0.1
            broadcast:
               None
            label:
               lo
            netmask:
               255.0.0.0
      inet6:
         |_
            ----------
            address:
               ::1
            prefixlen:

            scope:
               host
      up:
         True
minion2:
   ----------
   eth0:
      ----------
      hwaddr:
         08:00:27:04:3e:28
      inet:
         |_
            ----------
            address:
               10.0.2.15
            broadcast:
               10.0.2.255
            label:
               eth0
            netmask:
               255.255.255.0
      inet6:
         |_
            ----------
            address:
               fe80::a00:27ff:fe04:3e28
            prefixlen:

            scope:
               link
      up:
         True
   eth1:
      ----------
      hwaddr:
         08:00:27:a7:31:8e
      inet:
         |_
            ----------
            address:
               192.168.50.12
            broadcast:
               192.168.50.255
            label:
               eth1
            netmask:
               255.255.255.0
      inet6:
         |_
            ----------
            address:
               fe80::a00:27ff:fea7:318e
            prefixlen:

            scope:
               link
      up:
         True
   lo:
      ----------
      hwaddr:
         00:00:00:00:00:00
      inet:
         |_
            ----------
            address:
               127.0.0.1
            broadcast:
               None
            label:
               lo
            netmask:
               255.0.0.0
      inet6:
         |_
            ----------
            address:
               ::1
            prefixlen:

            scope:
               host
      up:
         True
```

### sys.doc执行模块

Salt函数可以发送到`sys.doc`执行模块。这用于直接从命令行获取任何模块的详细信息。Salt 函数是自记录的。所有函数文档都可以通过`sys.doc()`函数从 minions 中检索，该函数的定义如下。

```
salt '*' sys.doc
```

## 函数调用的参数

参数用于为函数调用提供附加数据。下面给出一个简单的论证示例。

```
salt '*' sys.doc pkg.install
```

这里，参数`pkg.install`是安装特定软件包的模块。

### Python函数

参数是函数的以空格分隔的参数。它允许将 python 代码作为参数传递，如下所示。

```
salt '*' cmd.exec_code python 'import sys;print sys.version'
```

它将产生以下`输出`-

```
minion2:
   2.7.6 (default, Oct 26 2016, 20:30:19) 
   [GCC 4.8.4]
minion1:
   2.7.6 (default, Oct 26 2016, 20:30:19) 
   [GCC 4.8.4]
```

同样，您也可以使用可选关键字和`YAML格式`。