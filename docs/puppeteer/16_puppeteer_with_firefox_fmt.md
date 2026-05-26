# 傀儡师 - 火狐

## 在 Firefox 中运行测试

我们可以在 `Firefox` 中运行 `Puppeteer` 开发的测试。必须记住，在 `Firefox` 中执行测试时，`Puppeteer` 使用其内部 `Firefox` 浏览器，而不是本地系统中安装的 `Firefox` 浏览器。

### 步骤 1
我们必须首先通过执行以下命令为 `Firefox` 浏览器安装 `Puppeteer`：
```
npm install puppeteer-firefox
```

![木偶师火狐](img/b1eef70ec7ad679152694830799f084a.png)

另外，我们还必须在代码中添加 `Firefox-Puppeteer` 库。
```
const f = require('puppeteer-firefox')
```

首先，请按照《`Puppeteer` 基本测试》一章中的步骤 1 至 2 进行操作，如下所示：

### 步骤 1
在创建 `node_modules` 文件夹的目录中创建一个新文件（`Puppeteer` 和 `Puppeteer` 核心的安装位置）。

`Puppeteer` 安装的详细信息将在 `Puppeteer` 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

### 步骤 2
输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

### 步骤 3
在创建的 `testcase1.js` 文件中添加以下代码。
```
//adding Puppeteer- Firefox library
const pt = require('puppeteer-firefox');
//adding headless flag to false
pt.launch().then(async browser => {
   //browser new page
   const p = await browser.newPage();
   //set viewpoint of browser page
   await p.setViewport({ width: 1000, height: 500 })
   //launch URL
   await p.goto('https://www.tutorialspoint.com/about/about_careers.htm')
   //get browser
   const v = await p.browser().version();
   console.log("Browser: " + v)
   //browser close
   await browser.close()
})
```

### 步骤 4
使用下面给出的命令执行代码：
```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令：
```
node testcase1.js
```

![火狐浏览器](img/db963bc189ff7ec4e71fd793b3d60621.png)

成功执行命令后，执行测试的浏览器 - `Firefox/65.0` 将打印在控制台中。