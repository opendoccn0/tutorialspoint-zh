# Kubernetes - 创建应用程序

* * *

为了创建用于 Kubernetes 部署的应用程序，我们需要首先在 Docker 上创建应用程序。这可以通过两种方式完成 -

*   通过下载
*   来自 Docker 文件

## 通过下载

现有镜像可以从 Docker hub 下载并存储在本地 Docker 注册表中。

为此，请运行 Docker **pull**命令。

```
$ docker pull --help
Usage: docker pull [OPTIONS] NAME[:TAG|@DIGEST]
Pull an image or a repository from the registry
   -a, --all-tags = false     Download all tagged images in the repository
   --help = false             Print usage

```

以下是上述代码的输出。

![应用程序输出](img/dbffb1ff424ae6b6f2aede23e00da423.png)

上面的屏幕截图显示了存储在我们本地 Docker 注册表中的一组图像。

如果我们想从包含要测试的应用程序的映像构建容器，我们可以使用 Docker run 命令来完成。

```
$ docker run –i –t unbunt /bin/bash

```

## 来自 Docker 文件

为了从 Docker 文件创建应用程序，我们需要首先创建一个 Docker 文件。

以下是 Jenkins Docker 文件的示例。

```
FROM ubuntu:14.04
MAINTAINER vipinkumarmishra@virtusapolaris.com
ENV REFRESHED_AT 2017-01-15
RUN apt-get update -qq && apt-get install -qqy curl
RUN curl https://get.docker.io/gpg | apt-key add -
RUN echo deb http://get.docker.io/ubuntu docker main > /etc/apt/↩
sources.list.d/docker.list
RUN apt-get update -qq && apt-get install -qqy iptables ca-↩
certificates lxc openjdk-6-jdk git-core lxc-docker
ENV JENKINS_HOME /opt/jenkins/data
ENV JENKINS_MIRROR http://mirrors.jenkins-ci.org
RUN mkdir -p $JENKINS_HOME/plugins
RUN curl -sf -o /opt/jenkins/jenkins.war -L $JENKINS_MIRROR/war-↩
stable/latest/jenkins.war
RUN for plugin in chucknorris greenballs scm-api git-client git ↩
ws-cleanup ;\
do curl -sf -o $JENKINS_HOME/plugins/${plugin}.hpi \
-L $JENKINS_MIRROR/plugins/${plugin}/latest/${plugin}.hpi ↩
; done
ADD ./dockerjenkins.sh /usr/local/bin/dockerjenkins.sh
RUN chmod +x /usr/local/bin/dockerjenkins.sh
VOLUME /var/lib/docker
EXPOSE 8080
ENTRYPOINT [ "/usr/local/bin/dockerjenkins.sh" ]

```

创建上述文件后，将其以 Dockerfile 的名称保存并 cd 到文件路径。然后，运行以下命令。

![运行命令](img/987bcb38038011e5d106b0e7cf95b904.png)

```
$ sudo docker build -t jamtur01/Jenkins .

```

镜像构建完成后，我们可以测试镜像是否工作正常以及是否可以转换为容器。

```
$ docker run –i –t jamtur01/Jenkins /bin/bash

```