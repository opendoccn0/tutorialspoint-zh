# OpenShift - CLI 操作

OpenShift CLI 能够执行应用程序的所有基本和高级配置、管理、添加和部署。

我们可以使用 `oc` 命令执行不同类型的操作。该客户端可帮助您在任何 OpenShift 或 Kubernetes 兼容平台上开发、构建、部署和运行应用程序。它还包括在 `adm` 子命令下管理集群的管理命令。

## 基本命令

下表列出了基本的 `oc` 命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc` 概念和类型介绍 |
| 2 | `oc login` 登录服务器 |
| 3 | `oc new-project` 请求一个新项目 |
| 4 | `oc new-app` 创建一个新应用程序 |
| 5 | `oc status` 显示当前项目的概述 |
| 6 | `oc project` 切换到另一个项目 |
| 7 | `oc projects` 显示现有项目 |
| 8 | `oc explain` 资源文档 |
| 9 | `oc cluster` 启动和停止 OpenShift 集群 |

### 登录

登录到您的服务器并保存登录信息以供后续使用。首次使用客户端的用户应运行此命令来连接到服务器，建立经过身份验证的会话，并将连接保存到配置文件。默认配置将保存到您的主目录中的 `.kube/config` 下。

登录所需的信息——例如用户名和密码、会话令牌或服务器详细信息可以通过标志提供。如果未提供，该命令将根据需要提示用户输入。

**用法**

```
oc login [URL] [options]
```

**例子**

```
# Log in interactively
oc login

# Log in to the given server with the given certificate authority file
oc login localhost:8443 --certificate-authority=/path/to/cert.crt

# Log in to the given server with the given credentials (will not prompt interactively)
oc login localhost:8443 --username=myuser --password=mypass
```

选项 -

`-p, --password` - 密码，如果未提供将提示
`-u, --username` - 用户名，如果未提供将提示
`--certificate-authority` - 证书颁发机构的证书文件路径
`--insecure-skip-tls-verify=false` - 如果为 `true`，则不会检查服务器证书的有效性。这将使您的 HTTPS 连接不安全
`--token` - 用于向 API 服务器进行身份验证的不记名令牌

要获取有关任何命令的完整详细信息，请使用 `oc <命令名称> --help` 命令。

## 构建和部署命令

下表列出了构建和部署命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc rollout` 管理 Kubernetes 部署或 OpenShift 部署 |
| 2 | `oc deploy` 查看、启动、取消或重试部署 |
| 3 | `oc rollback` 将应用程序的一部分恢复到之前的状态 |
| 4 | `oc new-build` 创建新的构建配置 |
| 5 | `oc start-build` 开始新的构建 |
| 6 | `oc cancel-build` 取消正在运行的、待处理的或新的构建 |
| 7 | `oc import-image` 从 Docker 注册表导入镜像 |
| 8 | `oc tag` 将现有图像标记到图像流中 |

## 应用程序管理命令

下表列出了应用程序管理命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc get` 显示一个或多个资源 |
| 2 | `oc describe` 显示特定资源或一组资源的详细信息 |
| 3 | `oc edit` 编辑服务器上的资源 |
| 4 | `oc set` 帮助设置对象特定功能的命令 |
| 5 | `oc label` 更新资源上的标签 |
| 6 | `oc annotate` 更新资源上的注释 |
| 7 | `oc expose` 将复制的应用程序公开为服务或路由 |
| 8 | `oc delete` 删除一项或多项资源 |
| 9 | `oc scale` 更改部署中的 Pod 数量 |
| 10 | `oc autoscale` 自动缩放部署配置、部署、复制、控制器或副本集 |
| 11 | `oc secrets` 管理秘密 |
| 12 | `oc serviceaccounts` 管理项目中的服务帐户 |

## 故障排除和调试命令

下表列出了故障排除和调试命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc logs` 打印资源的日志 |
| 2 | `oc rsh` 在 Pod 中启动 shell 会话 |
| 3 | `oc rsync` 在本地文件系统和 pod 之间复制文件 |
| 4 | `oc port-forward` 将一个或多个本地端口转发到 pod |
| 5 | `oc debug` 启动 pod 的新实例进行调试 |
| 6 | `oc exec` 在容器中执行命令 |
| 7 | `oc proxy` 运行 Kubernetes API 服务器的代理 |
| 8 | `oc attach` 附加到正在运行的容器 |
| 9 | `oc run` 在集群上运行特定镜像 |
| 10 | `oc cp` 将文件和目录复制到容器中或从容器中复制文件和目录 |

## 高级命令

下表列出了高级命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc adm` 管理集群的工具 |
| 2 | `oc create` 通过文件名或标准输入创建资源 |
| 3 | `oc replace` 用文件名或标准输入替换资源 |
| 4 | `oc apply` 通过文件名或标准输入将配置应用于资源 |
| 5 | `oc patch` 使用战略合并补丁更新资源的字段 |
| 6 | `oc process` 将模板处理为资源列表 |
| 7 | `oc export` 导出资源以便在其他地方使用 |
| 8 | `oc extract` 将机密或配置映射提取到磁盘 |
| 9 | `oc idle` 闲置可扩展资源 |
| 10 | `oc observe` 观察资源的变化并对其做出反应（实验） |
| 11 | `oc policy` 管理授权策略 |
| 12 | `oc auth` 检查授权 |
| 13 | `oc convert` 在不同 API 版本之间转换配置文件 |
| 14 | `oc import` 导入应用程序的命令 |

## 设置命令

下表列出了设置命令。

| 序号 | 命令和说明 |
| :--- | :--- |
| 1 | `oc logout` 结束当前服务器会话 |
| 2 | `oc config` 更改客户端的配置文件 |
| 3 | `oc whoami` 返回有关当前会话的信息 |
| 4 | `oc completion` 输出指定 shell（bash 或 zsh）的 shell 完成代码 |