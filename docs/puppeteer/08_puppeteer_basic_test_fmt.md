# Puppeteer - 基本测试

要开始对 Puppeteer 进行基本测试，我们必须遵循以下步骤 -

## 步骤 1
在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

## 步骤 2
输入文件名，例如 `testcase1.js`。

![测试用例1.js](img/9179cd961ae50f18611ac74efed962e6.png)

## 步骤 3
在该文件中添加以下代码 -

```javascript
//adding Puppeteer library
const pt = require('puppeteer');
pt.launch().then(async browser => {
   //browser new page
   const p = await browser.newPage();
   //set viewpoint of browser page
   await p.setViewport({ width: 1000, height: 500 })
   //launch URL
   await p.goto('https://www.tutorialspoint.com/index.htm')
   //capture screenshot
   await p.screenshot({
      path: 'tutorialspoint.png'
   });
   //browser close
   await browser.close()
})
```

## 步骤 4
使用以下命令执行代码 -

```bash
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```bash
node testcase1.js
```

![无头模式下的浏览器](img/15cb67b07c1de992276a788920198ebe.png)

成功执行该命令后，会在页面目录中创建一个名为 `tutorialspoint.png` 的新文件。它包含在浏览器中以无头模式启动的页面的捕获屏幕截图。