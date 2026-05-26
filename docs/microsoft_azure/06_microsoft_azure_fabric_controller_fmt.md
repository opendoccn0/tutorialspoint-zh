# Microsoft Azure - 结构控制器

Fabric 控制器是 Windows Azure 架构的重要组成部分。当想到 Windows Azure 提供的组件或服务时，我们想知道这一切是如何工作的以及云中发生了什么。从我们的角度来看，这似乎非常复杂。让我们研究一下这些服务的物理架构，以便更好地了解 `Fabric Controller`。

![织物控制器](img/861490f5f726191ffdde2b6f642a9b0e.png)

在数据中心内部，有许多机器或服务器通过交换机聚合在一起。可以说，`Fabric Controller` 是 Azure 服务的大脑，负责分析流程并做出决策。`Fabric` 是 Microsoft 数据中心中通过交换机聚合的一组机器。这些机器组成的组称为 `集群`。每个集群均由 `Fabric Controller` 管理和拥有。它们与这些机器一起被复制。它管理这些机器内的所有内容，例如负载均衡器、交换机等。每台机器都有一个在其内部运行的 `Fabric Agent`，并且 `Fabric Controller` 可以与每个 `Fabric Agent` 进行通信。

选择 Windows Azure 服务提供的虚拟机时，有五个选项可供选择。配置如下 -

|  | 记忆 | 中央处理器 | 实例存储 |
| --- | --- | --- | --- |
| 特小号 | 768MB | 单核1.0GHz | 20GB |
| 小的 | 1.75GB | 单核1.6GHz | 225GB |
| 中等的 | 3.5GB | 双核 1.6GHz | 490GB |
| 大的 | 7GB | 四核 1.6GHz | 1,000 GB |
| 特大号 | 14GB | 八核 1.6GHz | 2,040GB |

当用户选择其中一台虚拟机时，操作系统、补丁更新和软件更新均由 `Fabric Controller` 执行。它决定新应用程序应该在哪里运行，这是 `Fabric Controller` 最重要的功能之一。它还选择物理服务器来优化硬件利用率。

当在 Azure 中发布新应用程序时，还会附加一个以 `XML` 编写的应用程序配置文件。`Fabric Controller` 读取 Microsoft 数据中心中的这些文件并进行相应的设置。

除了管理特定应用程序的资源分配之外，它还监控计算和存储服务的运行状况。它还可以对系统进行故障恢复。

想象一下这样一种情况，四个 Web 角色实例正在运行，其中一个实例挂掉了。`Fabric Controller` 将立即启动一个新实例来替换失效的实例。同样，如果任何虚拟机发生故障，`Fabric Controller` 会分配一个新虚拟机。它还会在分配新机器后重置负载均衡器，以便它立即指向新机器。因此，所有智能任务均由 Windows Azure 架构中的 `Fabric Controller` 执行。

```
if (condVar > someVal) {console.log("xxx")}
```