# Puppeteer - 禁用 JavaScript

我们可以使用 Puppeteer 禁用 JavaScript。为此，我们必须根据请求/响应的类型来阻止请求/响应。让我们尝试通过禁用 JavaScript 来启动页面。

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
//Puppeteer library
const pt = require('puppeteer')
pt.launch().then(async browser => {
//browser new page
   const page = await browser.newPage()
   //monitor requests
   await page.setRequestInterception(true)
   //check resourceType is script
   page.on('request', request => {
      if (request.resourceType() === 'script')
         request.abort();
      else
         request.continue();
   })
   //launch application
   await page.goto('https://www.tutorialspoint.com/index.htm')
   //browser close
   await browser.close()
})
```

## 步骤 4

使用下面给出的命令执行代码 -

```bash
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```bash
node testcase1.js
```