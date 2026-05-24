# Kibana - 开发工具

* * *

我们可以使用Dev Tools在Elasticsearch中上传数据，而不需要使用Logstash。我们可以使用 Dev Tools 在 Kibana 中发布、放置、删除、搜索我们想要的数据。

要在 Kibana 中创建新索引，我们可以在开发工具中使用以下命令 -

## 使用 PUT 创建索引

创建索引的命令如下所示 -

```
PUT /usersdata?pretty

```

执行此操作后，将创建一个空索引用户数据。

![使用 PUT 创建索引](img/8f1a316a801d0f20dde39748500aef43.png)

我们已经完成了索引的创建。现在将在索引中添加数据 -

## 使用 PUT 将数据添加到索引

您可以将数据添加到索引，如下所示 -

![使用 PUT 添加数据](img/7865ff0c61ecb0be645633298a00cc65.png)

![使用索引添加数据](img/2cbab2a891d6808d318a4ee8a095196e.png)

我们将在 usersdata 索引中添加一条记录 -

![用户数据索引](img/9845ec3981f4a3260587df03fa2f715e.png)

所以我们在 usersdata 索引中有 2 条记录。

## 使用 GET 从索引中获取数据

我们可以得到记录 1 的详细信息如下 -

![使用 GET 建立索引](img/8ba7c03e217cfe0a0f6d39a47436e7db.png)

您可以按如下方式获取所有记录 -

![获取所有记录](img/ca54d7804b34fac657f1e982e56fd9a0.png)

这样，我们就可以从usersdata中获取所有记录，如上所示。

## 使用 PUT 更新索引中的数据

要更新记录，您可以执行以下操作 -

![使用 PUT 更新索引](img/036c645c1850d38198cd59120ae94c17.png)

我们已将名称从“Ervin Howell”更改为“Clementine Bauch”。现在我们可以从索引中获取所有记录并查看更新的记录，如下所示 -

![更新记录](img/38828cfeeda0b522221f5d1993f4bb27.png)

## 使用 DELETE 从索引中删除数据

您可以删除记录，如下所示 -

![使用 DELETE 建立索引](img/894237db42655019309a175339e586d1.png)

现在，如果您看到总记录，我们将只有一条记录 -

我们可以删除创建的索引，如下所示 -

![使用 DELETE 建立索引](img/f0da68aec1082413d1a55f56b826de3b.png)

![删除创建的索引](img/8aa64631f33a3e6e12c778442b74d336.png)

现在，如果您检查可用的索引，我们将不会有 usersdata 索引，因为已删除索引。