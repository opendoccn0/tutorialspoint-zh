# 名称选择器和类名称选择器

让我们首先了解名称选择器。

## 名称选择器

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。如果 `name` 属性的值在页面中仅使用一次，我们可以将其用作名称选择器。如果有多个同名元素，则仅识别页面上第一个匹配的元素。

### 句法

名称选择器的语法如下 -

```
const f = await page.$('[name="search"]')
```

让我们识别下图中突出显示的编辑框并输入文本 -

![苏醒](img/56d2b36a80b00b7a18855e33cc70400c.png)

上图中突出显示的元素的 `name` 属性值为 `search`。上述元素的名称选择器表达式应为 `[name="search"]`。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

`步骤 1` - 在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

`步骤 2` - 输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

`步骤 3` - 在创建的 `testcase1.js` 文件中添加以下代码。

```
//Puppeteer library
const pt= require('puppeteer')
async function selectorName(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage();
   //launch URL
   await page.goto('https://www.tutorialspoint.com/index.htm')
   //identify edit box with name
   const f = await page.$('[name="search"]')
   //enter text
   f.type("Puppeteer")
   //wait for sometime
   await page.waitForTimeout(4000)
   //browser close
   await browser.close()
}
selectorName()
```

`步骤 4` - 使用下面给出的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```

## 类名选择器

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。如果一个类名在一个页面中仅使用一次，我们可以将其用作类名选择器。如果有多个具有相同类名的元素，则仅识别页面上第一个匹配的元素。

### 句法

类名选择器的语法如下 -

```
const n = await page.$(".txtloc")
```

在下面的示例中，让我们识别具有类名 `heading` 的突出显示元素并获取其文本 - `About Tutorialspoint`。

![关于教程点](img/03af0455c039e8511319792be56c2a13.png)

上述元素的 `id` 选择器表达式应为 `.heading`。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

`步骤 1` - 在创建 `node_modules` 文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

`步骤 2` - 输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

`步骤 3` - 在创建的 `testcase1.js` 文件中添加以下代码。

```
//Puppeteer library
const pt= require('puppeteer')
async function getText(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://www.tutorialspoint.com/about/about_careers.htm')
   //identify element with class name
   const f = await page.$(".heading")
   //obtain text
   const text = await (await f.getProperty('textContent')).jsonValue()
   console.log("Text is: " + text)
}
getText()
```

`步骤 4` - 使用下面给出的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```

![基地终端](img/13a5a2d71e19477f506257f17abde013.png)

成功执行命令后，元素的文本 - `About Tutorialspoint` 将打印在控制台中。