# Kubernetes-节点

节点是 Kubernetes 集群中的一台工作机器，也称为 Minion。它们是工作单元，可以是物理、虚拟机或云实例。

每个节点都具有在其上运行 pod 所需的所有配置，例如代理服务和 kubelet 服务以及 Docker，用于在节点上创建的 pod 上运行 Docker 容器。

它们不是由 Kubernetes 创建的，而是由云服务提供商或物理机或虚拟机上的 Kubernetes 集群管理器在外部创建的。

Kubernetes 处理多个节点的关键组件是控制器管理器，它运行多种控制器来管理节点。为了管理节点，Kubernetes 创建一个节点对象，该对象将验证创建的对象是否是有效节点。

## 带选择器的服务

```yaml
apiVersion: v1
kind: node
metadata:
   name: < ip address of the node>
   labels:
      name: <lable name>
```

以 JSON 格式创建实际对象，如下所示 -

```json
{
   Kind: node
   apiVersion: v1
   "metadata": 
   {
      "name": "10.01.1.10",
      "labels"
      {
         "name": "cluster 1 node"
      }
   }
}
```

## 节点控制器

它们是在 Kubernetes master 中运行的服务的集合，并根据`metadata.name`持续监控集群中的节点。如果所有必需的服务都在运行，则该节点将得到验证，控制器将向该节点分配新创建的 Pod。如果它无效，那么master将不会为其分配任何pod，并且会等待它变得有效。

如果`–register-node`标志为 true ，Kubernetes master 会自动注册节点。

```bash
–register-node = true
```

然而，如果集群管理员想要手动管理它，那么可以通过转动平面来完成 -

```bash
–register-node = false
```