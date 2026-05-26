# Puppeteer - Xpath 属性

为了唯一地确定一个元素，我们可以借助 html 标签中的任何属性，也可以使用 html 标签上的属性组合。大多数情况下使用 `id` 属性，因为它对于页面来说是唯一的。

但是，如果 `id` 属性不存在，我们可以使用其他属性，例如类、名称等。如果 `id`、`name` 和 `class` 等属性不存在，我们可以利用仅对该标签可用的独特属性或属性及其值的组合来标识元素。为此，我们必须使用 `xpath` 表达式。

如果具有单个属性的 `xpath` 表达式标识多个元素，我们可以在 `xpath` 表达式中使用多个属性来定位单个元素。

## XPath 语法

仅具有一个属性的 `xpath` 的编写格式如下：

```
//tagname[@attribute='value']
```

对于多个属性，我们可以应用 `AND` 和 `OR` 条件。

使用 `AND` 条件编写 `xpath` 的格式：

```
//tagName[@attribute1='value1'] [@attribute2='value2']
```

或者，

```
//tagName[@attribute1='value1' and @attribute2='value2']
```

使用 `OR` 条件编写 `xpath` 的格式如下：

```
//tagName[@attribute1='value1' or @attribute2='value2']
```

我们还可以通过对属性应用 `NOT` 条件来识别元素。编写带有 `NOT` 条件的 `xpath` 的格式：

```
//tagname[not(@attribute='value')]
```

## 实际示例

让我们借助 `alt` 属性识别页面上下面突出显示的徽标，然后单击它。

![教程点类别](img/d40ec9d7e8ee1f149bf2d8b95bde7957.png)

元素的 `xpath` 应如下：

```
//img[@alt='tutorialspoint']
```

在这里，我们正在使用 `xpath` 选择器，因此我们必须使用方法：`page.$x(xpath value)`。有关此方法的详细信息将在 Puppeteer 定位器一章中讨论。

## 操作步骤

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示：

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

```javascript
//Puppeteer library
const pt= require('puppeteer')
async function selectorAttributeXpath(){
   //launch browser in headed mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://www.tutorialspoint.com/questions/index.php')
   //identify element with relative xpath then click
   const b = (await page.$x("//img[@alt='tutorialspoint']"))[0]
   b.click()
   //wait for sometime
   await page.waitForTimeout(4000)
   //obtain URL after click
   console.log(await page.url())
}
selectorAttributeXpath()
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

![苹果电脑](img/1092f7d722ee40909511651252136e61.png)

成功执行命令后，单击徽标图像时导航的页面 URL - `https://www.tutorialspoint.com/index.htm` 将打印在控制台中。