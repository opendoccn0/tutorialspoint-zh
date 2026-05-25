# Elasticsearch - IngestNode

* * *

| 索引.块.read_only | 1 对/错 | 设置为 true 可使索引和索引元数据只读，设置为 false 允许写入和元数据更改。 |

有时我们需要在索引文档之前对其进行转换。例如，我们想要从文档中删除一个字段或重命名一个字段然后对其建立索引。这是由摄取节点处理的。

集群中的每个节点都具有摄取能力，但也可以自定义为仅由特定节点处理。

## 涉及的步骤

摄取节点的工作涉及两个步骤 -

*   创建管道
*   创建文档

### 创建管道

首先创建一个包含处理器的管道，然后执行该管道，如下所示 -

```
PUT _ingest/pipeline/int-converter
{
   "description": "converts the content of the seq field to an integer",
   "processors" : [
      {
         "convert" : {
            "field" : "seq",
            "type": "integer"
         }
      }
   ]
}

```

运行上面的代码，我们得到以下结果 -

```
{
   "acknowledged" : true
}

```

### 创建文档

接下来我们使用管道转换器创建一个文档。

```
PUT /logs/_doc/1?pipeline=int-converter
{
   "seq":"21",
   "name":"Tutorialspoint",
   "Addrs":"Hyderabad"
}

```

运行上面的代码，我们得到如下所示的响应 -

```
{
   "_index" : "logs",
   "_type" : "_doc",
   "_id" : "1",
   "_version" : 1,
   "result" : "created",
   "_shards" : {
      "total" : 2,
      "successful" : 1,
      "failed" : 0
   },
   "_seq_no" : 0,
   "_primary_term" : 1
}

```

接下来我们使用 GET 命令搜索上面创建的文档，如下所示 -

```
GET /logs/_doc/1

```

运行上面的代码，我们得到以下结果 -

```
{
   "_index" : "logs",
   "_type" : "_doc",
   "_id" : "1",
   "_version" : 1,
   "_seq_no" : 0,
   "_primary_term" : 1,
   "found" : true,
   "_source" : {
      "Addrs" : "Hyderabad",
      "name" : "Tutorialspoint",
      "seq" : 21
   }
}

```

上面你可以看到21已经变成了一个整数。

### 无管道

现在我们在不使用管道的情况下创建一个文档。

```
PUT /logs/_doc/2
{
   "seq":"11",
   "name":"Tutorix",
   "Addrs":"Secunderabad"
}
GET /logs/_doc/2

```

运行上面的代码，我们得到以下结果 -

```
{
   "_index" : "logs",
   "_type" : "_doc",
   "_id" : "2",
   "_version" : 1,
   "_seq_no" : 1,
   "_primary_term" : 1,
   "found" : true,
   "_source" : {
      "seq" : "11",
      "name" : "Tutorix",
      "Addrs" : "Secunderabad"
   }
}

```

您可以在上面看到 11 是一个没有使用管道的字符串。