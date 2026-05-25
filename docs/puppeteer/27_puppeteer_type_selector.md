# Puppeteer - 类型选择器

* * *

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。如果一个标签在一个页面中只使用一次，我们可以将它用作类型选择器。如果有多个元素具有相同的标签，则仅识别页面上第一个匹配的元素。

## 句法

类型选择器的语法如下 -

```
const n = await page.$("h4")

```

在下面的示例中，让我们识别具有标记名 h4 的突出显示元素并获取其文本 - 您正在浏览在线教育的最佳资源。

![浏览](img/c6bca8e642f477a49510b3a4c0ea4199.png)

首先，请按照 Puppeteer 基本测试一章中的步骤 1 到 2 进行操作，如下所示：

**步骤 1** - 在创建 node_modules 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 node_modules 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

**步骤 2** - 输入文件名，例如 testcase1.js。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

**步骤 3** - 在创建的 testcase1.js 文件中添加以下代码。

```
//Puppeteer library
const pt= require('puppeteer')
async function selectorType(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://www.tutorialspoint.com/index.htm')
   //identify element with type selector
   const n = await page.$("h4")
   //obtain text
   const text = await (await n.getProperty('textContent')).jsonValue()
   console.log("Text is: " + text)
}
selectorType()

```

**步骤 4** - 使用下面给出的命令执行代码 -

```
node <filename>

```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js

```

![最佳资源](img/99030a6855c8f07c815d6040e1a9cd45.png)

命令成功执行后，元素上的文本 - 您正在浏览在线教育的最佳资源将打印在控制台中。