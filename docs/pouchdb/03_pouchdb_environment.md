# PouchDB - 环境

* * *

本章介绍如何在系统中下载并安装 PouchDB。

## 安装 PouchDB

为了使用 PouchDB，您需要下载**.js**文件并将其包含在脚本中。以下是安装 PouchDB 的步骤。

### 步骤1

单击以下链接访问 PouchDB 网站的主页 -

[https://PouchDB.com/](https://pouchdb.com/)

![PouchDB 主页](img/fd9b2be98b456828299ec2c6e70546f3.png)

### 第2步

单击网页右上角的“下载”按钮，如上面的屏幕截图所示。这将在您的系统中下载**PouchDB-5.3.0.min.js**。

### 步骤3

**将PouchDB-5.3.0.min.js**复制并粘贴到您的工作目录，并将其包含在 JavaScript 中，如以下命令所示。

```
<script src = "PouchDB-5.3.0.min.js"></script>

```

## 使用 Node.js 安装 Pouch

您还可以将 PouchDB 安装为 Node.js 模块。以下是使用 Node.js 安装 PouchDB 的步骤。

### 步骤1

按照[咖啡脚本](/coffeescript/coffeescript_environment.htm)教程的安装 Node.js 部分中给出的步骤安装 Node.js。

### 第2步

打开命令提示符并执行以下命令。这将在您的系统中安装 PouchDB 节点模块。

```
npm install --save PouchDB

```

## 下载 CouchDB

离线时，PouchDB 在本地存储数据并像应用程序一样工作。您可以通过连接兼容的服务器在线访问它。我们知道 PouchDB 可以连接到 CouchDB，所以我们也安装 CouchDB。以下是安装 CouchDB 的步骤。

### 步骤1

CouchDB 的官方网站是[http://couchdb.apache.org](http://couchdb.apache.org/)。如果您点击给定的链接，您可以访问CouchDB官方网站的主页，如下图所示。

![下载CouchDB](img/044a3841c1b94f3dcbe8c24ab5b6b7cc.png)

### 第2步

如果您点击下载按钮，将进入一个页面，其中提供了各种格式的 CouchDB 下载链接。下面的快照说明了同样的情况。

![CouchDB 下载链接格式](img/02ac6a1329e6ad6cdca24c3e0bfb3135.png)

### 步骤3

选择 Windows 系统的下载链接，然后选择提供的镜像之一开始下载。

## 安装 CouchDB

Windows 可执行**文件 setup-couchdb-1.6.1_R16B02.exe**文件将下载到您的系统上。运行安装文件并继续安装。

**在系统中成功安装 CouchDB 后，打开安装 CouchDB 的文件夹，转到 bin 文件夹，然后通过运行名为couchdb.bat**的脚本文件启动服务器。

安装后，通过访问以下链接打开 CouchDB 的内置 Web 界面 - **http://127.0.0.1:5984/**。如果一切顺利，这将为您提供一个网页，其中将包含以下输出。

```
{                 
   "couchdb":"Welcome","uuid":"c8d48ac61bb497f4692b346e0f400d60",
   "version":"1\. 6.1",
   "vendor": {
      "version":"1.6.1","name":"The Apache Software Foundation"
   } 
}

```

您可以使用以下 URL 与 CouchDB Web 界面进行交互 -

```
http://127.0.0.1:5984/_utils/

```

这显示了 Futon 的索引页面，它是 CouchDB 的 Web 界面。

![网页界面](img/d77270a5e69c67e29b7651bf49ad44c1.png)