# 傀儡师 - 安装

* * *

下面列出了 Puppeteer 的安装步骤 -

**步骤 1** - 安装 NodeJS。

关于如何安装NodeJs的细节在NodeJS安装章节中有详细讨论。

**步骤 2** - 创建一个空文件夹，例如在某个位置创建 puppeteer。

**步骤 3** - 启动 Visual Studio Code 应用程序，然后单击“打开文件夹”链接并导入我们在步骤 2 中创建的文件夹。

![启动 Visual Studio](img/88d77eb98029d864b87ade072f641c55.png)

有关如何安装 VS Code 的详细信息，请参阅 VS Code 配置一章。

**步骤 4** - 打开终端并从当前目录移动到我们在步骤 2 中创建的空文件夹的目录。然后运行以下命令 -

```
npm

```

**步骤 5** - 对于 Puppeteer 安装，运行下面提到的命令 -

```
npm install puppeteer

```

或者，

```
npm i puppeteer

```

![傀儡师安装](img/1663d50a1621dece0cca24e8693e4e13.png)

**步骤 6** - 要安装 Puppeteer 核心，请运行下面提到的命令 -

```
npm i puppeteer-core

```

**步骤 7** - 安装 Puppeteer 和 Puppeteer core 后，我们将在步骤 2 中创建的空文件夹中找到生成的 node_modules 文件夹和 package.json 文件。

![安装 Puppeteer](img/0d4f6e1c6056ca795293767a7ea4cb8a.png)

**步骤 8** - 在进行测试时，我们必须在代码中添加以下 Puppeteer 库。

```
const pt = require('puppeteer')

```