# Kubernetes - Kubectl 命令

---

`Kubectl`控制 Kubernetes 集群。它是 Kubernetes 的关键组件之一，安装完成后可以在任何计算机的工作站上运行。它具有管理集群中节点的能力。

`kubectl`命令用于交互和管理 Kubernetes 对象和集群。在本章中，我们将通过`kubectl`讨论 Kubernetes 中使用的一些命令。

## kubectl annotate

它更新资源上的注释。

```bash
$kubectl annotate [--overwrite] (-f FILENAME | TYPE NAME) KEY_1=VAL_1 ...
KEY_N = VAL_N [--resource-version = version]
```

例如，

```bash
kubectl annotate pods tomcat description = 'my frontend'
```

## kubectl api-versions

它打印集群上支持的 API 版本。

```bash
$ kubectl api-version;
```

## kubectl apply

它能够通过文件或标准输入配置资源。

```bash
$ kubectl apply –f <filename>
```

## kubectl attach

这会将内容附加到正在运行的容器。

```bash
$ kubectl attach <pod> –c <container>
$ kubectl attach 123456-7890 -c tomcat-conatiner
```

## kubectl autoscale

用于自动缩放定义的 Pod，例如部署、副本集、复制控制器。

```bash
$ kubectl autoscale (-f FILENAME | TYPE NAME | TYPE/NAME) [--min = MINPODS] --
max = MAXPODS [--cpu-percent = CPU] [flags]
$ kubectl autoscale deployment foo --min = 2 --max = 10
```

## kubectl cluster-info

它显示集群信息。

```bash
$ kubectl cluster-info
```

## kubectl cluster-info dump

它转储有关集群的相关信息以进行调试和诊断。

```bash
$ kubectl cluster-info dump
$ kubectl cluster-info dump --output-directory = /path/to/cluster-state
```

## kubectl config

修改`kubeconfig`文件。

```bash
$ kubectl config <SUBCOMMAD>
$ kubectl config –-kubeconfig <String of File name>
```

## kubectl config current-context

它显示当前上下文。

```bash
$ kubectl config current-context
#deploys the current context
```

## kubectl config delete-cluster

从`kubeconfig`中删除指定的集群。

```bash
$ kubectl config delete-cluster <Cluster Name>
```

## kubectl config delete-context

从`kubeconfig`中删除指定的上下文。

```bash
$ kubectl config delete-context <Context Name>
```

## kubectl config get-clusters

显示`kubeconfig`中定义的集群。

```bash
$ kubectl config get-cluster
$ kubectl config get-cluster <Cluser Name>
```

## kubectl config get-contexts

描述一个或多个上下文。

```bash
$ kubectl config get-context <Context Name>
```

## kubectl config set-cluster

设置 Kubernetes 中的集群条目。

```bash
$ kubectl config set-cluster NAME [--server = server] [--certificateauthority =
path/to/certificate/authority] [--insecure-skip-tls-verify = true]
```

## kubectl config set-context

在 kubernetes 入口点中设置上下文条目。

```bash
$ kubectl config set-context NAME [--cluster = cluster_nickname] [--
user = user_nickname] [--namespace = namespace]
$ kubectl config set-context prod –user = vipin-mishra
```

## kubectl config set-credentials

在`kubeconfig`中设置用户条目。

```bash
$ kubectl config set-credentials cluster-admin --username = vipin --
password = uXFGweU9l35qcif
```

## kubectl config set

在`kubeconfig`文件中设置单独的值。

```bash
$ kubectl config set PROPERTY_NAME PROPERTY_VALUE
```

## kubectl config unset

它取消设置`kubectl`中的特定组件。

```bash
$ kubectl config unset PROPERTY_NAME PROPERTY_VALUE
```

## kubectl config use-context

设置`kubectl`文件中的当前上下文。

```bash
$ kubectl config use-context <Context Name>
```

## kubectl config view

```bash
$ kubectl config view
$ kubectl config view –o jsonpath='{.users[?(@.name == "e2e")].user.password}'
```

## kubectl cp

将文件和目录复制到容器中或从容器中复制文件和目录。

```bash
$ kubectl cp <Files from source> <Files to Destinatiion>
$ kubectl cp /tmp/foo <some-pod>:/tmp/bar -c <specific-container>
```

## kubectl create

通过文件名或标准输入创建资源。为此，接受`JSON`或`YAML`格式。

```bash
$ kubectl create –f <File Name>
$ cat <file name> | kubectl create –f -
```

以同样的方式，我们可以使用`create`命令和`kubectl`创建列出的多个内容。

*   部署
*   名称空间
*   配额
*   秘密 docker 注册表
*   秘密
*   秘密通用
*   秘密 TLS
*   服务帐户
*   服务集群IP
*   服务负载均衡器
*   服务节点端口

## kubectl delete

按文件名、标准输入、资源和名称删除资源。

```bash
$ kubectl delete –f ([-f FILENAME] | TYPE [(NAME | -l label | --all)])
```

## kubectl describe

描述 kubernetes 中的任何特定资源。显示资源或一组资源的详细信息。

```bash
$ kubectl describe <type> <type name>
$ kubectl describe pod tomcat
```

## kubectl drain

用于排出节点以进行维护。它为节点做好维护准备。这会将节点标记为不可用，因此不应为其分配将要创建的新容器。

```bash
$ kubectl drain tomcat –force
```

## kubectl edit

用于结束服务器上的资源。这允许直接编辑可以通过命令行工具接收的资源。

```bash
$ kubectl edit <Resource/Name | File Name)
Ex.
$ kubectl edit rc/tomcat
```

## kubectl exec

这有助于在容器中执行命令。

```bash
$ kubectl exec POD <-c CONTAINER > -- COMMAND < args...>
$ kubectl exec tomcat 123-5-456 date
```

## kubectl expose

用于将 Kubernetes 对象（例如 pod、复制控制器和服务）公开为新的 Kubernetes 服务。它能够通过正在运行的容器或`yaml`文件公开它。

```bash
$ kubectl expose (-f FILENAME | TYPE NAME) [--port=port] [--protocol = TCP|UDP]
[--target-port = number-or-name] [--name = name] [--external-ip = external-ip-ofservice]
[--type = type]
$ kubectl expose rc tomcat –-port=80 –target-port = 30000
$ kubectl expose –f tomcat.yaml –port = 80 –target-port =
```

## kubectl get

此命令能够获取集群上有关 Kubernetes 资源的数据。

```bash
$ kubectl get [(-o|--output=)json|yaml|wide|custom-columns=...|custom-columnsfile=...|
go-template=...|go-template-file=...|jsonpath=...|jsonpath-file=...]
(TYPE [NAME | -l label] | TYPE/NAME ...) [flags]
```

例如，

```bash
$ kubectl get pod <pod name>
$ kubectl get service <Service name>
```

## kubectl logs

它们用于获取 Pod 中容器的日志。打印日志可以定义 pod 中的容器名称。如果`POD`只有一个容器，则无需定义其名称。

```bash
$ kubectl logs [-f] [-p] POD [-c CONTAINER]
Example
$ kubectl logs tomcat.
$ kubectl logs –p –c tomcat.8
```

## kubectl port-forward

它们用于将一个或多个本地端口转发到 Pod。

```bash
$ kubectl port-forward POD [LOCAL_PORT:]REMOTE_PORT
[...[LOCAL_PORT_N:]REMOTE_PORT_N]
$ kubectl port-forward tomcat 3000 4000
$ kubectl port-forward tomcat 3000:5000
```

## kubectl replace

能够通过文件名或`stdin`替换资源。

```bash
$ kubectl replace -f FILENAME
$ kubectl replace –f tomcat.yml
$ cat tomcat.yml | kubectl replace –f -
```

## kubectl rolling-update

在复制控制器上执行滚动更新。通过一次更新一个`POD`，将指定的复制控制器替换为新的复制控制器。

```bash
$ kubectl rolling-update OLD_CONTROLLER_NAME ([NEW_CONTROLLER_NAME] --
image = NEW_CONTAINER_IMAGE | -f NEW_CONTROLLER_SPEC)
$ kubectl rolling-update frontend-v1 –f freontend-v2.yaml
```

## kubectl rollout

它能够管理部署的推出。

```bash
$ Kubectl rollout <Sub Command>
$ kubectl rollout undo deployment/tomcat
```

除了上述之外，我们还可以使用`rollout`执行多项任务，例如 -

*   推出历史
*   推出暂停
*   推出简历
*   推出状态
*   推出撤消

## kubectl run

`run`命令能够在 Kubernetes 集群上运行映像。

```bash
$ kubectl run NAME --image = image [--env = "key = value"] [--port = port] [--
replicas = replicas] [--dry-run = bool] [--overrides = inline-json] [--command] --
[COMMAND] [args...]
$ kubectl run tomcat --image = tomcat:7.0
$ kubectl run tomcat –-image = tomcat:7.0 –port = 5000
```

## kubectl scale

它将缩放 Kubernetes 部署、ReplicaSet、复制控制器或作业的大小。

```bash
$ kubectl scale [--resource-version = version] [--current-replicas = count] --
replicas = COUNT (-f FILENAME | TYPE NAME )
$ kubectl scale –-replica = 3 rs/tomcat
$ kubectl scale –replica = 3 tomcat.yaml
```

## kubectl set image

它更新 Pod 模板的图像。

```bash
$ kubectl set image (-f FILENAME | TYPE NAME)
CONTAINER_NAME_1 = CONTAINER_IMAGE_1 ... CONTAINER_NAME_N = CONTAINER_IMAGE_N
$ kubectl set image deployment/tomcat busybox = busybox ngnix = ngnix:1.9.1
$ kubectl set image deployments, rc tomcat = tomcat6.0 --all
```

## kubectl set resources

用于设置资源的内容。它使用 Pod 模板更新对象的资源/限制。

```bash
$ kubectl set resources (-f FILENAME | TYPE NAME) ([--limits = LIMITS & --
requests = REQUESTS]
$ kubectl set resources deployment tomcat -c = tomcat --
limits = cpu = 200m,memory = 512Mi
```

## kubectl top node

它显示`CPU/内存/存储`使用情况。`top`命令允许您查看节点的资源消耗情况。

```bash
$ kubectl top node [node Name]
```

相同的命令也可以用于`pod`。