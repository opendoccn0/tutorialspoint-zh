# Puppeteer - 非无头执行

默认情况下，Puppeteer 在无头 Chromium 中执行测试。这意味着如果我们使用 Puppeteer 运行测试，那么我们将无法在浏览器中查看执行情况。

要启用 headless 模式执行，我们必须在代码中添加参数：`headless:false`。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

## 步骤 1
在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

## 步骤 2
输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

## 步骤 3
在创建的 `testcase1.js` 文件中添加以下代码。

```javascript
//adding Puppeteer library
const pt = require('puppeteer');
//adding headless flag to false
pt.launch({headless:false}).then(async browser => {
   //browser new page
   const p = await browser.newPage();
   //set viewpoint of browser page
   await p.setViewport({ width: 1000, height: 500 })
   //launch URL
   await p.goto('https://www.tutorialspoint.com/about/about_careers.htm');
})
```

## 步骤 4
使用下面给出的命令执行代码 -

```bash
node <filename>
```

因此，在我们的示例中，我们将运行下面提到的命令 -

```bash
node testcase1.js
```

![关于职业](img/cb9f989a9299eecd95c3d2e32c942d42.png)

命令成功执行后，我们将看到执行以 head 模式被触发。