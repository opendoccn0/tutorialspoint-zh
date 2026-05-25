# Jenkins - 安装

* * *

## 下载Jenkins

Jenkins 的官方网站是[Jenkins](https://jenkins-ci.org/)。如果您点击给定的链接，您可以访问 Jenkins 官方网站的主页，如下所示。

![下载Jenkins1](img/fe7f8fd78b6dd0fcd56e43a35c58e70b.png)

默认情况下，最新版本和长期支持版本可供下载。过去的版本也可供下载。单击下载部分中的长期支持版本选项卡。

![下载Jenkins2](img/ff4a6067e480de64df96aebdb91459ab.png)

单击链接“较旧但稳定的版本”下载 Jenkins war 文件。

## 启动Jenkins

打开命令提示符。从命令提示符中，浏览到 jenkins.war 文件所在的目录。运行以下命令

```
D:\>Java –jar Jenkins.war

```

该命令运行后，将运行各种任务，其中之一是提取 war 文件，该任务由名为 winstone 的嵌入式 Web 服务器完成。

```
D:\>Java –jar Jenkins.war
Running from: D:\jenkins.war
Webroot: $user.home/ .jenkins
Sep 29, 2015 4:10:46 PM winstone.Logger logInternal
INFO: Beginning extraction from war file

```

一旦处理完成且没有重大错误，命令提示符的输出中将出现以下行。

```
INFO: Jenkins is fully up and running

```

## 访问Jenkins

一旦 Jenkins 启动并运行，就可以从链接访问 Jenkins - **http://localhost:8080**

此链接将打开 Jenkins 仪表板。

![访问Jenkins](img/ba18df59231a0c69a1969fbfd32c8f1b.png)