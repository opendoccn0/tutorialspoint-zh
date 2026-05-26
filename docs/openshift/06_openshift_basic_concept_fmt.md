# OpenShift - 基本概念

在开始实际设置和部署应用程序之前，我们需要了解 OpenShift V3 中使用的一些基本术语和概念。

## 容器和镜像

### 图片

这些是 OpenShift 的基本构建块，由 Docker 镜像组成。在 OpenShift 上的每个 Pod 中，集群都有自己的镜像在其中运行。当我们配置 Pod 时，我们有一个将从注册表中池化的字段。此配置文件将拉取映像并将其部署在集群节点上。

```yaml
apiVersion: v1
kind: pod
metadata:
   name: Tesing_for_Image_pull -----------> Name of Pod
      spec:
containers:
- name: neo4j-server ------------------------> Name of the image
image: <Name of the Docker image>----------> Image to be pulled
imagePullPolicy: Always ------------->Image pull policy
command: [“echo”, “SUCCESS”] -------------------> Massage after image pull
```

为了从中提取并创建图像，请运行以下命令。`OC`是登录后与 OpenShift 环境通信的客户端。

```bash
$ oc create –f Tesing_for_Image_pull
```

### 容器

当 Docker 镜像部署到 OpenShift 集群上时，就会创建该文件。在定义任何配置时，我们在配置文件中定义容器部分。一个容器内可以运行多个镜像，集群节点上运行的所有容器均由 OpenShift Kubernetes 管理。

```yaml
spec:
   containers:
   - name: py ------------------------> Name of the container
   image: python----------> Image going to get deployed on container
   command: [“python”, “SUCCESS”]
   restartPocliy: Never --------> Restart policy of container
```

以下是定义在其中运行多个映像的容器的规范。

```yaml
apiVersion: v1
kind: Pod
metadata:
   name: Tomcat
spec:
   containers:
   - name: Tomcat
   image: tomcat: 8.0
   ports:
   - containerPort: 7500
      imagePullPolicy: Always
      -name: Database
      Image: mongoDB
      Ports:
      - containerPort: 7501
imagePullPolicy: Always
```

在上面的配置中，我们定义了一个多容器 Pod，里面有 Tomcat 和 MongoDB 两个镜像。

## Pod 和服务

### 豆荚

Pod 可以定义为 OpenShift (Kubernetes) 集群节点内容器及其存储的集合。一般来说，我们有两种类型的 Pod，从单容器 Pod 到多容器 Pod。

`单容器 Pod` - 这些可以使用 `OC` 命令或基本配置 yml 文件轻松创建。

```bash
$ oc run <name of pod> --image = <name of the image from registry>
```

使用简单的 yaml 文件创建它，如下所示。

```yaml
apiVersion: v1
kind: Pod
metadata:
   name: apache
spec:
   containers:
   - name: apache
   image: apache: 8.0
   ports:
      - containerPort: 7500
imagePullPolicy: Always
```

创建上述文件后，它将使用以下命令生成一个 pod。

```bash
$ oc create –f apache.yml
```

`多容器 Pod` - 多容器 Pod 是指其中运行多个容器的 Pod。它们是使用 yaml 文件创建的，如下所示。

```yaml
apiVersion: v1
kind: Pod
metadata:
   name: Tomcat
spec:
   containers:
   - name: Tomcat
   image: tomcat: 8.0
   ports:
      - containerPort: 7500
imagePullPolicy: Always
   -name: Database
   Image: mongoDB
   Ports:
      - containerPort: 7501
imagePullPolicy: Always
```

创建完这些文件后，我们就可以简单地使用与上面相同的方法来创建容器。

`服务` - 由于我们有一组在 pod 内运行的容器，因此我们有一个可以定义为 pod 逻辑集的服务。它是 Pod 之上的一个抽象层，提供单个 IP 和 DNS 名称，通过该名称可以访问 Pod。服务有助于管理负载平衡配置并非常轻松地扩展 Pod。在 OpenShift 中，服务是一个 REST 对象，其神化可以发布到 OpenShift master 上的 `apiService` 以创建新实例。

```yaml
apiVersion: v1
kind: Service
metadata:
   name: Tutorial_point_service
spec:
   ports:
      - port: 8080
         targetPort: 31999
```

## 构建和流式传输

### 构建

在 OpenShift 中，构建是将镜像转换为容器的过程。是将源代码转换为图像的处理。此构建过程按照将源代码构建为映像的预定义策略进行。

构建过程处理多种策略和来源。

### 制定策略

*   `源到图像` - 这基本上是一个工具，有助于构建可复制的图像。这些镜像始终处于准备阶段，可以使用 `Docker run` 命令运行。
*   `Docker Build` - 这是通过运行简单的 `Docker` 构建命令使用 `Dockerfile` 构建图像的过程。
*   `自定义构建` - 这些是用于创建基本 `Docker` 映像的构建。

### 构建源

`Git` - 当 `git` 存储库用于构建图像时使用此源。`Dockerfile` 是可选的。源代码中的配置如下所示。

```yaml
source:
type: "Git"
git:
   uri: "https://github.com/vipin/testing.git"
   ref: "master"
contextDir: "app/dir"
dockerfile: "FROM openshift/ruby-22-centos7\nUSER example"
```

`Dockerfile` - `Dockerfile` 用作配置文件中的输入。

```yaml
source:
   type: "Dockerfile"
   dockerfile: "FROM ubuntu: latest
   RUN yum install -y httpd"
```

`图像流` - 图像流是在拉取图像后创建的。图像流的优点是它会查找新版本图像的更新。这用于比较由标签标识的任意数量的 `Docker` 格式的容器映像。

创建新图像时，图像流可以自动执行操作。所有构建和部署都可以监视图像操作并相应地执行操作。以下是我们如何定义构建流。

```yaml
apiVersion: v1
kind: ImageStream
metadata:
   annotations:
      openshift.io/generated-by: OpenShiftNewApp
   generation: 1
   labels:
      app: ruby-sample-build
   selflink: /oapi/v1/namespaces/test/imagestreams/origin-ruby-sample
   uid: ee2b9405-c68c-11e5-8a99-525400f25e34
spec: {}
status:
   dockerImageRepository: 172.30.56.218:5000/test/origin-ruby-sample
   tags:
   - items:
      - created: 2016-01-29T13:40:11Z
      dockerImageReference: 172.30.56.218:5000/test/origin-apache-sample
      generation: 1
      image: vklnld908.int.clsa.com/vipin/test
   tag: latest
```

## 路线和模板

### 路线

在 OpenShift 中，路由是一种通过创建和配置外部可访问的主机名来向外部世界公开服务的方法。路由和端点用于将服务公开给外部世界，用户可以从外部世界使用名称连接 (`DNS`) 来访问定义的应用程序。

在 OpenShift 中，路由是使用 OpenShift 管理员在集群上部署的路由器创建的。路由器用于将 `HTTP (80)` 和 `https (443)` 端口绑定到外部应用程序。

以下是路由支持的不同类型的协议 -

*   `HTTP`协议
*   `HTTPS`
*   `TSL` 和网络套接字

配置服务时，选择器用于配置服务并查找使用该服务的端点。以下是我们如何使用适当的协议创建服务和该服务的路由的示例。

```json
{
   "kind": "Service",
   "apiVersion": "v1",
   "metadata": {"name": "Openshift-Rservice"},
   "spec": {
      "selector": {"name":"RService-openshift"},
      "ports": [
         {
            "protocol": "TCP",
            "port": 8888,
            "targetPort": 8080
         }
      ]
   }
}
```

接下来，运行以下命令并创建服务。

```bash
$ oc create -f ~/training/content/Openshift-Rservice.json
```

这是服务创建后的样子。

```bash
$ oc describe service Openshift-Rservice

Name:              Openshift-Rservice
Labels:            <none>
Selector:          name = RService-openshift
Type:              ClusterIP
IP:                172.30.42.80
Port:              <unnamed> 8080/TCP
Endpoints:         <none>
Session Affinity:  None
No events.
```

使用以下代码创建服务路由。

```json
{
   "kind": "Route",
   "apiVersion": "v1",
   "metadata": {"name": "Openshift-service-route"},
   "spec": {
      "host": "hello-openshift.cloudapps.example.com",
      "to": {
         "kind": "Service",
         "name": "OpenShift-route-service"
      },
      "tls": {"termination": "edge"}
   }
}
```

当使用 `OC` 命令创建路由时，会创建一个新的路由资源实例。

### 模板

模板在 OpenShift 中被定义为标准对象，可以多次使用。它使用用于创建多个对象的占位符列表进行参数化。这可以用来创建任何东西，从 `Pod` 到网络，用户有权创建这些内容。如果将图像中 `CLI` 或 `GUI` 界面的模板上传到项目目录，则可以创建对象列表。

```yaml
apiVersion: v1
kind: Template
metadata:
   name: <Name of template>
   annotations:
      description: <Description of Tag>
      iconClass: "icon-redis"
      tags: <Tages of image>
objects:
   - apiVersion: v1
   kind: Pod
   metadata:
      name: <Object Specification>
spec:
   containers:
      image: <Image Name>
      name: master
      ports:
      - containerPort: <Container port number>
         protocol: <Protocol>
labels:
   redis: <Communication Type>
```

## 认证与授权

### 验证

在 OpenShift 中，在配置 `master` 和客户端结构时，`master` 提供了 `OAuth` 服务器的内置功能。`OAuth` 服务器用于生成令牌，用于对 `API` 进行身份验证。由于 `OAuth` 作为 `master` 的默认设置，因此我们默认使用“允许所有”身份提供程序。存在不同的身份提供程序，可以在`/etc/openshift/master/master-config.yaml`进行配置。

`OAuth` 中存在不同类型的身份提供者。

*   `允许全部`
*   `全部拒绝`
*   `HT密码`
*   `LDAP`
*   `基本认证`

### 允许全部

```yaml
apiVersion: v1
   kind: Pod
   metadata:
      name: redis-master
   spec:
      containers:
         image: dockerfile/redis
         name: master
      ports:
      - containerPort: 6379
         protocol: TCP
      oauthConfig:
      identityProviders:
      - name: my_allow_provider
         challenge: true
         login: true
      provider:
         apiVersion: v1
         kind: AllowAllPasswordIdentityProvider
```

### 全部拒绝

```yaml
apiVersion: v1
kind: Pod
metadata:
   name: redis-master
spec:
   containers:
      image: dockerfile/redis
   name: master
   ports:
   - containerPort: 6379
      protocol: TCP
   oauthConfig:
   identityProviders:
   - name: my_allow_provider
      challenge: true
      login: true
   provider:
      apiVersion: v1
      kind: DenyAllPasswordIdentityProvider
```

### HT密码

为了使用 `HTPasswd`，我们需要首先在主机上设置 `Httpd-tools`，然后按照与其他机器相同的方式进行配置。

```yaml
identityProviders:
   - name: my_htpasswd_provider
      challenge: true
      login: true
      provider:
         apiVersion: v1
         kind: HTPasswdPasswordIdentityProvider
```

### 授权

授权是 `OpenShift master` 的一项功能，用于验证用户的身份。这意味着它会检查尝试执行操作的用户，以查看该用户是否有权在给定项目上执行该操作。这有助于管理员控制对项目的访问。

授权策略使用控制 -

*   `规则`
*   `角色`
*   `绑定`

授权评估是使用 -

*   `身份`
*   `行动`
*   `绑定`

使用政策 -

*   `集群政策`
*   `当地政策`