# Puppeteer - 绝对 Xpath

为了唯一地确定一个元素，我们可以借助 html 标签中的任何属性，也可以使用 html 标签上的属性组合。大多数情况下使用 `id` 属性，因为它对于页面来说是唯一的。

但是，如果 `id` 属性不存在，我们可以使用其他属性，例如类、名称等。如果 `id`、`name`、`class` 等属性不存在，我们可以利用仅对该标签可用的不同属性或属性及其值的组合来标识元素。为此，我们必须使用 `xpath` 表达式。另外，如果页面上的元素是动态的，那么 `xpath` 选择器可能是一个不错的选择器。

`Xpath` 可以有两种类型 - 绝对路径和相对路径。绝对 `xpath` 以 `/` 符号开头，从根节点开始直到我们想要识别的元素。下面给出了相同的示例。

```
/html/body/div[1]/div/div[1]/a
```

让我们借助绝对 `xpath` 识别页面上下面突出显示的徽标，然后单击它。

![Puppeteer 教程点](img/ceb8873b5ef5db8a0e99f62f545a8bc4.png)

徽标的绝对 `xpath` 如下 -

```
html/body/header/div[4]/div[1]/div[1]/a/img.
```

在这里，我们正在使用 `xpath` 选择器，因此我们必须使用方法：`page.$x(xpath value)`。有关此方法的详细信息将在 Puppeteer 定位器一章中讨论。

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
async function selectorAbsoluteXpath(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://www.tutorialspoint.com/about/about_careers.htm')
   //identify element with absolute xpath then click
   const b = (await page.$x("/html/body/header/div[4]/div[1]/div[1]/a/img"))[0]
   b.click()
   //wait for sometime
   await page.waitForTimeout(4000)
   //obtain URL after click
   console.log(await page.url())
}
selectorAbsoluteXpath()
```

`步骤 4` - 使用下面提到的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```

![puppeteer_tutorialspoint1.png](img/1b61ad2b1225bb1f95ab76a59357bce7.png)

成功执行命令后，单击徽标图像时导航的页面 URL - [https://www.tutorialspoint.com/index.htm](https://www.tutorialspoint.com/index.htm)将打印在控制台中。