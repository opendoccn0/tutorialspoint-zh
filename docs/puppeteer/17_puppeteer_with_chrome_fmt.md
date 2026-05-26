## 使用Puppeteer在Chrome中进行测试

默认情况下，用 Puppeteer 编写的测试在 Chrome 或 Chromium 浏览器中以无头模式执行。另外，我们必须在代码中添加以下 Puppeteer 库。

```
const pt = require('puppeteer')
```

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

### 步骤 1
在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

### 步骤 2
输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

### 步骤 3
在创建的 `testcase1.js` 文件中添加以下代码。

```
//adding Puppeteer library
const pt = require('puppeteer');
pt.launch().then(async browser => {
   //browser new page
   const p = await browser.newPage();
   //set viewpoint of browser page
   await p.setViewport({ width: 1000, height: 500 })
   //launch URL
   await p.goto('https://www.tutorialspoint.com/index.htm')
   //get browser
   const v = await p.browser().version();
   console.log("Browser: " + v)
   //browser close
   await browser.close()
})
```

### 步骤 4
使用下面给出的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```

![无头Chrome](img/8e70f0fb9f8b4ee1b768f7a6f667e50e.png)

成功执行命令后，执行测试的浏览器 - `HeadlessChrome/92.0.4512.0` 将打印在控制台中。