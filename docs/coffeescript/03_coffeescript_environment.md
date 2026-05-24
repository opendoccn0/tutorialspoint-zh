# CoffeeScript - 环境

* * *

CoffeeScript 最新版本的编译器是用 CoffeeScript 本身编写的。要在没有浏览器的情况下在系统中运行 CoffeeScript 文件，您需要 JavaScript 运行时。

## Node.js

Node.js 是一个 JavaScript 框架，用于开发网络服务器应用程序。它还充当 JavaScript 和操作系统之间的桥梁。

CoffeeScript 的命令行版本作为 Node.js 包分发。因此，要在系统中安装 CoffeeScript（命令行），首先需要安装 node.js。

## 安装 Node.js

以下是在系统中下载并安装 Node.js 的步骤。

### 步骤1

访问[NodeJS 主页](https://nodejs.org/en/)并通过单击下面给出的快照中突出显示的按钮下载其 Windows 稳定版本。

![主页](img/8799f8cfa63ad9f3a54e698329c8207c.png)

### 第2步

单击后，名为**node-v5.50-x64的***.msc*文件将下载到您的系统中，运行下载的文件以启动 Node.js 设置。这是 Node.js 设置向导的欢迎页面的快照。

**![点击下一步](img/489a74381e3878d6d2e94a069aea7fe9.png)

### 步骤3

单击 Node.js 设置向导的欢迎页面中的下一步按钮，这将引导您进入最终用户许可协议页面。接受许可协议并单击“下一步”按钮，如下所示。

![许可协议](img/2b5af377016baaf1dad20d6fe4cbb43b.png)

### 步骤4

在下一页中，您需要将目标文件夹设置为要安装 Node.js 的路径。将路径更改为所需文件夹，然后单击“下一步”按钮。

![设置目标文件夹](img/751cc2b8cdca81641dae64ba736b0fd1.png)

### 步骤5

在**“自定义安装”**页面中，选择 Node.js 运行时来安装 node.exe 文件，然后单击“下一步”。

![自定义设置](img/6794cfd14aa12b74bb26b3f558010e3a.png)

### 步骤6

最后，单击“安装”按钮，这将开始 Node.js 安装。

![单击安装](img/52112bd3510ddb1e164696ad96d48156.png)

单击 Node.js 设置向导的“完成”按钮（如下所示）以完成 Node.js 安装。

![单击“完成”](img/3a41343a6b1af78c15b0a223fe464d08.png)

## 安装 CoffeeScript

Node.js 为您提供命令提示符（**Node.js 命令提示符**）。您可以通过在其中输入以下命令来全局安装 CoffeeScript。

```
c:\> npm install -g coffeescript

```

执行上述命令后，CoffeeScript 将通过生成以下输出安装在您的系统中。

![安装 CoffeeScript](img/d50a9b9509ef4a54ec9d645dc61269a1.png)

## 确认

您可以通过键入以下命令来验证 CoffeeScript 的安装。

```
c:\> coffee -v

```

成功安装后，此命令将为您提供 CoffeeScript 的版本，如下所示。

![确认](img/9327b9020ab553dded59f3d7286b5a6b.png)**