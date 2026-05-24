# Angular 2 - CLI

* * *

命令行界面 (CLI) 可用于创建我们的 Angular JS 应用程序。它还有助于为应用程序创建单元和端到端测试。

Angular CLI 的官方网站是[https://cli.angular.io/](https://cli.angular.io/)

![角.io](img/4033c51b6f8a88ebd3ab827b2fa954db.png)

如果单击“开始”选项，您将被定向到 CLI 的 github 存储库[https://github.com/angular/angular-cli](https://github.com/angular/angular-cli)

![Angular.cli](img/c08ee71feadaf1ff477d485d67da76b4.png)

现在让我们看看可以使用 Angular CLI 做的一些事情。

## 安装命令行界面

**注意**- 请确保系统上安装了 Python。Python可以从网站[https://www.python.org/下载](https://www.python.org/)

![Python](img/d2c8ad570757b1d5fcf8e7eba98d3186.png)

第一步是安装 CLI。我们可以使用以下命令来做到这一点 -

```
npm install –g angular-cli

```

现在，在任意目录中创建一个名为 angularCLI 的新文件夹并发出上述命令。

![Angular.cli 目录](img/515194b11292e12d045bbce52a1cc8f7.png)

完成后，CLI 将被安装。

![CLI已安装](img/57b7185e745ebf4fbb17225299ff6b27.png)

## 创建项目

可以使用以下命令创建 Angular JS 项目。

### 句法

```
ng new Project_name

```

### 参数

**Project_name** - 这是需要创建的项目的名称。

### 输出

没有任何。

### 例子

让我们执行以下命令来创建一个新项目。

```
ng new demo2

```

它将自动创建文件并开始下载必要的 npm 包。

![npm 包](img/3275e83114c8a3b09463562afdea3f83.png)

现在在 Visual Studio code 中，我们可以打开新创建的项目。

![新创建的项目](img/b125a33933013d3aaa606563925bc1b0.png)

## 运行项目

要运行该项目，您需要发出以下命令 -

```
ng server

```

![服务器](img/c03c9fb6fe82abad6fdcdbf9d17f70a8.png)

正在运行的应用程序的默认端口号是 4200。您可以浏览到该端口并查看正在运行的应用程序。

![APP作品](img/b18bf679e7894c6fa333cfbe83b704f8.png)