# 电子 - 安装

* * *

要开始使用 Electron 进行开发，您需要安装 Node 和 npm（节点包管理器）。如果您还没有这些，请转到[节点设置](/nodejs/nodejs_environment_setup.htm)以在本地系统上安装节点。通过在终端中运行以下命令来确认已安装 Node 和 npm。

```
node --version
npm --version

```

上面的命令将生成以下输出 -

```
v6.9.1
3.10.8

```

每当我们使用 npm 创建项目时，我们都需要提供一个**package.json**文件，其中包含有关我们项目的所有详细信息。npm 使我们可以轻松设置此文件。让我们建立我们的开发项目。

*   启动终端/cmd，创建一个名为 hello-world 的新文件夹，然后使用 cd 命令打开该文件夹。

*   现在要使用 npm 创建 package.json 文件，请使用以下命令。

```
npm init

```

*   它会要求您提供以下信息 -

![Package.json 创建](img/366d346a7b52fe597291307ccaba5c54.png)

只需按住 Enter 键，然后在“作者姓名”字段中输入您的姓名即可。

创建一个新文件夹并使用 cd 命令将其打开。现在运行以下命令来全局安装 Electron。

```
$ npm install -g electron-prebuilt

```

一旦执行，您可以通过运行以下命令来检查 Electron 是否安装正确：

```
$ electron --version

```

你应该得到输出 -

```
v1.4.13

```

现在我们已经设置了 Electron，让我们继续使用它创建我们的第一个应用程序。