# MongoDB-GridFS

* * *

**GridFS**是用于存储和检索大型文件（例如图像、音频文件、视频文件等）的 MongoDB 规范。它是一种用于存储文件的文件系统，但其数据存储在 MongoDB 集合中。GridFS 能够存储甚至超过其 16MB 文档大小限制的文件。

GridFS 将文件分成块，并将每个数据块存储在单独的文档中，每个文档的最大大小为 255k。

默认情况下，GridFS 使用两个集合**fs.files**和**fs.chunks**来存储文件的元数据和块。每个块由其唯一的 _id ObjectId 字段标识。fs.files 作为父文档。**fs.chunks 文档中的files_id**字段将块链接到其父块。

以下是 fs.files 集合的示例文档 -

```
{
   "filename": "test.txt",
   "chunkSize": NumberInt(261120),
   "uploadDate": ISODate("2014-04-13T11:32:33.557Z"),
   "md5": "7b762939321e146569b07f72c62cca4f",
   "length": NumberInt(646)
}

```

该文档指定文件名、块大小、上传日期和长度。

以下是 fs.chunks 文档的示例文档 -

```
{
   "files_id": ObjectId("534a75d19f54bfec8a2fe44b"),
   "n": NumberInt(0),
   "data": "Mongo Binary Data"
}

```

## 将文件添加到 GridFS

**现在，我们将使用put**命令使用 GridFS 存储 mp3 文件。为此，我们将使用MongoDB 安装文件夹的 bin 文件夹中的**mongofiles.exe实用程序。**

打开命令提示符，导航到 MongoDB 安装文件夹的 bin 文件夹中的 mongofiles.exe 并输入以下代码 -

```
>mongofiles.exe -d gridfs put song.mp3

```

这里，**gridfs**是将存储文件的数据库的名称。如果数据库不存在，MongoDB 将自动动态创建一个新文档。Song.mp3 是上传文件的名称。要查看数据库中文件的文档，您可以使用查找查询 -

```
>db.fs.files.find()

```

上面的命令返回以下文档 -

```
{
   _id: ObjectId('534a811bf8b4aa4d33fdf94d'), 
   filename: "song.mp3", 
   chunkSize: 261120, 
   uploadDate: new Date(1397391643474), md5: "e4f53379c909f7bed2e9d631e15c1c41",
   length: 10401959 
}

```

我们还可以使用上一个查询中返回的文档 ID，使用以下代码查看 fs.chunks 集合中存在的与存储文件相关的所有块 -

```
>db.fs.chunks.find({files_id:ObjectId('534a811bf8b4aa4d33fdf94d')})

```

就我而言，查询返回 40 个文档，这意味着整个 mp3 文档被分为 40 个数据块。