# Chef - Chef-Client 作为守护进程

将 Chef-Client 作为守护进程运行有助于了解任何时间点所有节点的状态。这有助于随时运行 Chef-Client。

## 先决条件

该节点应向 Chef 服务器注册，并且应运行 `chef-client`，且不会出现任何错误。

## 守护进程模式下的 Chef-Client

以守护进程模式启动 `chef-client`，每 30 分钟运行一次。

```
user@server:~$ sudo chef-client -i 1800
```

在上面的代码中，`-i` 允许在所需节点上以守护进程模式运行 `chef-client`，`1800` 秒定义 `chef-client` 守护进程应每 30 分钟运行一次。

## 验证守护进程运行

验证 `chef-client` 是否作为守护进程运行。

```
user@server:~$ ps auxw | grep chef-client
```

上面的命令将 `grep` `chef-client` 正在运行的守护进程。

## 其他方法

我们可以将 `chef-client` 作为 `cron` 作业运行，而不是作为守护进程运行。

```
user@server:~$ subl /etc/cron.d/chef_client
PATH=/usr/local/bin:/usr/bin:/bin
# m h dom mon dow user command
*/15 * * * * root chef-client -l warn | grep -v 'retrying [1234]/5 in'
```

上述 `cron` 作业将每 15 分钟运行一次。