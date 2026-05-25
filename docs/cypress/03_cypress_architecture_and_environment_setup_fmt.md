# Cypress - 架构和环境设置

Cypress架构如下图所示 -

![Cypress建筑](img/724e50f20761170e433019081988b1af.png)

上图来源为[https://www.tutorialspoint.com/cypress-architecturetest-automation](https://www.tutorialspoint.com/cypress-architecture-test-automation)

像 Selenium 这样的自动化工具通过在浏览器外部运行来工作。然而，Cypress 有不同的架构。它在浏览器中运行。Cypress 基本上基于服务器 - Node.js。

Cypress 与 Node.js 持续交互，并且它们相互协调工作。因此，Cypress 可用于测试应用程序的前端和后端。

因此，Cypress 能够处理在 UI 上实时执行的任务，同时还可以执行浏览器之外的操作。

## Cypress和Selenium之间的区别

Cypress 和 Selenium 之间的基本区别如下 -

| 柏 | Selenium |
| --- | --- |
| 它基于 JavaScript。 | 它基于 Java、C#、Python 和 JavaScript。 |
| 它有小的社区支持 | 它有很大的社区支持。 |
| 它包括内置的视频捕捉功能。 | 没有内置的视频捕获功能。 |
| 没有可用的 API 来处理选项卡/子窗口。 | 可用于处理选项卡/子窗口的 API。 |
| 无法进行并行执行。 | 可以进行并行执行。 |
| 只需要安装 npm。 | 需要添加补充 Jars、库等作为项目依赖项。 |

## Cypress环境设置

### 安装Node.js

对于 Cypress 环境设置，请访问链接 - [https://nodejs.org/en/download/](https://nodejs.org/en/download/)。将出现的屏幕如下 -

![Nodejs](img/47a39ce01dcdd7071ec926ebc433a72b.png)

应有 Windows 和 macOS 安装程序。我们必须根据本地操作系统获取软件包。

对于 64 位 Windows 配置，将出现以下弹出窗口以保存安装程序。

![节点.v14.15](img/bbbb2f689ad00348959f7e353f6ddbcb.png)

安装完成后，将在程序文件中创建一个`nodejs`文件。应注意该文件的路径。

### 设置环境变量

然后，从开始输入环境变量，如下所示 -

![环境变量](img/e3ffb03084b83e44532a21797fcdaeab.png)

在“系统属性”弹出窗口中，移至“高级”，单击“环境变量”。然后单击“确定”。

![系统属性高级](img/b2487a507b7b0d94e597cf3f30465c18.png)

在“环境变量”弹出窗口中，移至“系统变量”部分，然后单击“新建”。

![系统变量](img/4e03570740a8cc9c165df469c7d972da.png)

在“新建系统变量”弹出窗口的“变量名称”和“变量值”字段中分别输入`NODE_HOME`和`node.js`路径（如前所述）。

![新系统变量](img/86b8b223fc43d8cc4d0ef937be84d396.png)

### 安装Visual Studio Code

设置完`node.js`文件的路径后，我们将在任何所需位置创建一个空文件夹（例如`cypressautomation`）。

接下来，我们需要一个 JavaScript 编辑器来为 Cypress 编写代码。为此，我们可以从链接 [https://code.visualstudio.com/](https://code.visualstudio.com/) 下载 Visual Studio Code。

根据本地操作系统，选择正确的软件包 -

![本地操作系统](img/67d88346dd1146480182007aa296cf77.png)

下载可执行文件并完成所有安装步骤后，Visual Studio Code 将启动。

![视觉工作室](img/fd6ac59f0582398245da085229f764a7.png)

从“文件”菜单中选择“打开文件夹”选项。然后，将`CypressAutomation`文件夹（我们之前创建的）添加到 Visual Studio Code 中。

![Cypress自动化文件夹](img/13bdb5b2abf6ec73697b19d04883bc46.png)

### 初始化项目并安装Cypress

我们需要从终端使用以下命令创建`package.json`文件 -

我们必须输入包名称、描述等详细信息，如下图所示 -

```
npm init
```

完成后，将使用我们提供的信息在项目文件夹中创建`package.json`文件。

![包裹](img/559707090e981148ad93dbd4a5095742.png)

完成后，将使用我们提供的信息在项目文件夹中创建`package.json`文件。

![项目文件夹](img/de0c9bdf247b84b96e6312f6b95a0f31.png)

最后，要安装 Cypress，请运行以下命令 -

```
npm install cypress --save-dev
```

您将得到以下输出 -

![安装Cypress](img/6a69eaa7d750e3d00680ee6167673b3c.png)