# Puppeteer - 基本命令

* * *

下面列出了 Puppeteer 的一些基本命令 -

## 标题（）

该命令用于获取当前页面的标题。

### 句法

语法如下 -

```
await page.title()

```

## 网址（）

该命令用于获取当前在浏览器中启动的应用程序的URL。

### 句法

语法如下 -

```
await page.url()

```

## 内容（）

该命令用于获取页面源代码。

### 句法

语法如下 -

```
await page.content()

```

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

**步骤 1** - 在创建 node_modules 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 node_modules 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

**步骤 2** - 输入文件名，例如 testcase1.js。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

**步骤 3** - 在创建的 testcase1.js 文件中添加以下代码。

```
//adding Puppeteer library
const pt = require('puppeteer');
pt.launch().then(async browser => {
   //browser new page
   const p = await browser.newPage();
   //set viewpoint of browser page
   await p.setViewport({ width: 1000, height: 500 })
   //launch URL
   await p.goto('https://www.tutorialspoint.com/questions/index.php')
   //obtain page title
   console.log("Page title: " + await p.title())
   //obtain URL
   console.log("Url: " + await p.url())
   //browser close
   await browser.close()
})

```

**步骤 4** - 使用下面给出的命令执行代码 -

```
node <filename>

```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js

```

![终端](img/5ba84b2b07373a0b2da2450a0fdcd7db.png)

命令成功执行后，页面标题 - 最佳技术问题和解答将打印在控制台中。此外，URL - [www.tutorialspoint.com/questions/index.php](https://www.tutorialspoint.com/questions/index.php)也会打印在控制台中。执行是在无头模式下进行的。