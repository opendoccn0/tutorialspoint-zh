# Puppeteer - 处理框架

---

html 代码中的框架由`frames`/`iframe`标签表示。Puppeteer 可以通过从主页切换到框架来处理框架。要使用框架内的元素，首先我们必须借助定位器来识别框架。`contentFrame`方法用于访问框架内的元素。

## 句法

处理帧的语法如下：

```javascript
const f = await page.$("frame[name='frame-bottom']")
const m = await f.contentFrame()
```

让我们看看框架内元素的 html 代码并获取其中的文本 - BOTTOM。

![底部](img/800810e076bdfc00ee8c9eb088023261.png)

上图中突出显示的标记名是`frame`，其`name`属性的值为`frame-bottom`。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示：

### 步骤 1

在创建`node_modules`文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建`node_modules`文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

### 步骤 2

输入文件名，例如`testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

### 步骤 3

在创建的`testcase1.js`文件中添加以下代码。

```javascript
//Puppeteer library
const pt= require('puppeteer')
async function frameHandle(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://the-internet.herokuapp.com/nested_frames')
   //identify frame
   const f = await page.$("frame[name='frame-bottom']")
   //move to frame
   const x = await f.contentFrame();
   //identify element inside frame
   const n = await x.$("body")
   //get text
   const v = await (await n.getProperty("textContent")).jsonValue()
   console.log(v)
}
frameHandle()
```

### 步骤 4

使用命令执行代码：

```bash
node <filename>
```

因此，在我们的示例中，我们将运行命令：

```bash
node testcase1.js
```

![终端控制台](img/76570de008a4c56af1fba0acd79290f8.png)

命令成功执行后，框架内的文本 - BOTTOM 将打印在控制台中。