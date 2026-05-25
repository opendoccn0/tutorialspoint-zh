# Puppeteer - 相对 Xpath

* * *

为了唯一地确定一个元素，我们可以借助 html 标签中的任何属性，也可以使用 html 标签上的属性组合。大多数情况下使用 id 属性，因为它对于页面来说是唯一的。

但是，如果 id 属性不存在，我们可以使用其他属性，例如类、名称等。如果 id、name 和 class 等属性不存在，我们可以利用仅对该标签可用的独特属性或属性及其值的组合来标识元素。

为此，我们必须使用 xpath 表达式。另外，如果页面上的元素是动态的，那么 xpath 选择器可能是一个不错的选择器。

## 相对Xpath

Xpath 可以有两种类型 - 绝对路径和相对路径。相对 xpath 从要定位的元素开始，而不是从根开始。

它以 // 符号开头，表示任何后代。它的优点是，即使在 DOM 中删除或添加元素，特定元素的相对 xpath 也不会受到影响。

要通过属性获取相对路径，xpath 表达式如下 -

```
//tagname[@attribute='value'].

```

让我们借助 alt 属性识别页面上下面突出显示的徽标，然后单击它。

![教程point1.png](img/6bf50de3f993860de241c21e08d7ca6a.png)

下面给出了元素的相对 xpath

```
//img[@alt='tutorialspoint'].

```

在这里，我们正在使用 xpath 选择器，因此我们必须使用方法：page.$x(xpath value)。有关此方法的详细信息将在“Puppeteer 定位器”一章中讨论。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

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
async function selectorRelativeXpath(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   a wait page.goto('https://www.tutorialspoint.com/questions/index.php')
   //identify element with relative xpath then click
   const b = (await page.$x("//img[@alt='tutorialspoint']"))[0]
   b.click()
   //wait for sometime
   //wait for sometime
   await page.waitForTimeout(4000)
   //obtain URL after click
   console.log(await page.url())
}
selectorRelativeXpath()

```

**步骤 4** - 使用下面给出的命令执行代码 -

```
node <filename>

```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js

```

![终端](img/13025ac235694c06e6ce1145b006f2a4.png)

成功执行命令后，单击徽标图像时导航的页面 URL - [https://www.tutorialspoint.com/index.htm](https://www.tutorialspoint.com/index.htm)将打印在控制台中。