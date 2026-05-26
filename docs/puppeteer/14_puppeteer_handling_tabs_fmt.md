# Puppeteer - 处理选项卡

我们可以使用以下方法处理 Puppeteer 中的选项卡 -

## `newPage()`

我们可以使用浏览器对象中提供的此方法打开一个新选项卡。

### 句法

语法如下 -

```javascript
const p = await browser.newPage()
```

## `close()`

我们可以关闭使用此方法打开的选项卡。

### 句法

语法如下 -

```javascript
await p.close()
```

## `browser.close()`

我们可以使用浏览器对象中可用的此方法关闭所有打开的选项卡。

### 句法

语法如下 -

```javascript
await browser.close()
```

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

**步骤 1** - 在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

**步骤 2** - 输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

**步骤 3** - 在创建的 `testcase1.js` 文件中添加以下代码。

```javascript
//adding Puppeteer library
const pt = require('puppeteer')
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

**步骤 4** - 使用下面给出的命令执行代码 -

```bash
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```bash
node testcase1.js
```

![教程点](img/c9a3a9e2db48a5b7c0d216bfe90018f4.png)

成功执行该命令后，会在页面目录中创建一个名为 `tutorialspoint.png` 的新文件。它包含在浏览器中启动的页面的捕获屏幕截图。