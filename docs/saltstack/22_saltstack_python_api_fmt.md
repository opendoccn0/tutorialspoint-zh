# SaltStack - Python API

Salt 提供对其所有命令的编程访问。Salt为Salt系统的每个部分提供了不同的模块。让我们在本章中学习 python API 的基础知识以及如何运行基本的 salt 命令。

## 配置

`salt.config`模块用于访问 Salt 配置详细信息。

```python
import salt.config
opts = salt.config.client_config('/etc/salt/master')
```

在这里，`client_config`读取 salt 配置文件并将配置详细信息作为字典返回。

## 装载机

`salt.loader`模块用于加载Salt中的各个模块，例如grains、minion等。

```python
import salt.loader
opts = salt.config.minion_config('/etc/salt/minion')
grains = salt.loader.grains(opts)
```

在这里，`Grains`读取 Salt 系统中 Grains 的详细信息并将其返回。

## 客户端模块

`salt.client`模块用于以编程方式执行 salt、salt-call 和 salt-SSH 命令。

最重要的 Python 类如下 -

*   `salt.client.LocalClient`
*   `salt.client.Caller`
*   `salt.client.ssh.client.SSHClient`

大多数客户端模块提供的主要功能是`cmd`。该函数包装 CLI 选项并执行它，类似于命令行，并将结果作为 python 数据结构返回。

### 本地客户端

`LocalClient`用于从master向salt minions发送命令，并将结果返回给master。

```python
import salt.client

local = salt.client.LocalClient()
local.cmd('*', 'test.ping')
```

它将产生以下输出-

```
{'minion1': True, 'minion2': True }
```

### 呼叫者

`Caller`用于以编程方式运行`salt-call`并返回结果。

```python
import salt.client
caller = salt.client.Caller()
caller.cmd('test.ping')
```

它将产生以下输出-

```
True
```

### SSH客户端

`SSHCient`用于以编程方式运行`salt-ssh`并返回结果。

```python
import salt.client.ssh.client
ssh = salt.client.ssh.client.SSHClient()
ssh.cmd('*', 'test.ping')
```

它将产生以下输出-

```
{'minion1': True, 'minion2': True }
```

### 云客户端

`salt.cloud`模块用于以编程方式执行`salt-cloud`命令。

```python
client = salt.cloud.CloudClient(path = '/etc/salt/cloud')
```

云模块提供创建虚拟机（`create`）、销毁虚拟机（`destroy`）、列出云提供商提供的映像（`list_images`）、列出云提供商的位置（`list_locations`）、列出云提供商的机器大小（`list_sizes`）的功能， ETC。