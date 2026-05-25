# ArangoDB - 如何部署

* * *

在本章中，我们将描述部署 ArangoDB 的各种可能性。

## 部署：单实例

我们已经在前面的一章中学习了如何部署 Linux (Ubuntu) 的单个实例。现在让我们看看如何使用 Docker 进行部署。

## 部署：Docker

对于使用 docker 进行部署，我们将在我们的计算机上安装 Docker。[有关 Docker 的更多信息，请参阅我们的Docker](https://www.tutorialspoint.com/docker/index.htm)教程。

安装 Docker 后，您可以使用以下命令 -

```
docker run -e ARANGO_RANDOM_ROOT_PASSWORD = 1 -d --name agdb-foo -d
arangodb/arangodb

```

它将创建并启动 ArangoDB 的 Docker 实例，标识名称为**agdbfoo**作为 Docker 后台进程。

终端还将打印进程标识符。

默认情况下，端口 8529 保留给 ArangoDB 监听请求。此外，您可能已链接的所有 Docker 应用程序容器都会自动使用此端口。