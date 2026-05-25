# MongoDB - 环境

* * *

现在让我们看看如何在 Windows 上安装 MongoDB。

## 在 Windows 上安装 MongoDB

[要在 Windows 上安装 MongoDB，请首先从https://www.mongodb.com/download-center](https://www.mongodb.com/download-center)下载最新版本的 MongoDB 。

![MongoDB云](img/568de8c56b092056df09c14011cf4873.png)

输入所需的详细信息，选择***“服务器”***选项卡，在其中您可以选择 MongoDB 的版本、操作系统和打包为：

![Mongodb社区](img/504f65d2b9b71f4c8f0141ce35acb3b9.png)

现在安装下载的文件，默认情况下，它将安装在文件夹**C:\Program Files\**中。

MongoDB 需要一个数据文件夹来存储其文件。MongoDB 数据目录的默认位置是 c:\data\db。因此，您需要使用命令提示符创建此文件夹。执行以下命令序列。

```
C:\>md data
C:\md data\db

```

然后您需要指定将**dbpath设置为****mongod.exe**中创建的目录。同样，请发出以下命令。

在命令提示符中，导航到 MongoDB 安装文件夹中当前的 bin 目录。假设我的安装文件夹是**C:\Program Files\MongoDB**

```
C:\Users\XYZ>d:cd C:\Program Files\MongoDB\Server\4.2\bin
C:\Program Files\MongoDB\Server\4.2\bin>mongod.exe --dbpath "C:\data" 

```

这将在控制台输出上显示**等待连接消息，这表明 mongod.exe 进程正在成功运行。**

现在要运行 MongoDB，您需要打开另一个命令提示符并发出以下命令。

```
C:\Program Files\MongoDB\Server\4.2\bin>mongo.exe
MongoDB shell version v4.2.1
connecting to: mongodb://127.0.0.1:27017/?compressors=disabled&gssapiServiceName=mongodb
Implicit session: session { "id" : UUID("4260beda-f662-4cbe-9bc7-5c1f2242663c") }
MongoDB server version: 4.2.1
>

```

这将表明MongoDB已安装并运行成功。下次运行 MongoDB 时，您只需发出命令。

```
C:\Program Files\MongoDB\Server\4.2\bin>mongod.exe --dbpath "C:\data"
C:\Program Files\MongoDB\Server\4.2\bin>mongo.exe

```

## 在 Ubuntu 上安装 MongoDB

运行以下命令导入 MongoDB 公共 GPG 密钥 -

```
sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv 7F0CEB10

```

使用以下命令创建 /etc/apt/sources.list.d/mongodb.list 文件。

```
echo 'deb http://downloads-distro.mongodb.org/repo/ubuntu-upstart dist 10gen' 
   | sudo tee /etc/apt/sources.list.d/mongodb.list

```

现在发出以下命令来更新存储库 -

```
sudo apt-get update

```

接下来使用以下命令安装 MongoDB -

```
apt-get install mongodb-10gen = 4.2

```

在上面的安装中，2.2.3是当前发布的MongoDB版本。确保始终安装最新版本。现在MongoDB已经安装成功了。

## 启动MongoDB

```
sudo service mongodb start

```

## 停止 MongoDB

```
sudo service mongodb stop

```

## 重启MongoDB

```
sudo service mongodb restart

```

要使用 MongoDB，请运行以下命令。

```
mongo

```

这会将您连接到正在运行的 MongoDB 实例。

## MongoDB 帮助

要获取命令列表，请在 MongoDB 客户端中键入**db.help() 。**这将为您提供命令列表，如以下屏幕截图所示。

![数据库帮助](img/6a624511dbad4693ac1b6cf4341ca885.png)

## MongoDB 统计

要获取有关 MongoDB 服务器的统计信息，请在 MongoDB 客户端中键入命令**db.stats() 。**这将显示数据库名称、数据库中的集合和文档数量。该命令的输出如以下屏幕截图所示。

![数据库统计](img/2ab84a172021f63b165f76c4287490d7.png)