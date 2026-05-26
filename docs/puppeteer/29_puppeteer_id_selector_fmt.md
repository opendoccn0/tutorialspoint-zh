# Puppeteer - ID 选择器

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。`id` 属性通常在页面中是唯一的，可以用作 `id` 选择器。与所有选择器相比，它是一个非常有用的定位器，可以加快自动化测试的执行速度。

## 句法

`Id` 选择器的语法如下 -

```
const n = await page.$("#loc")
```

在下面的示例中，让我们识别具有 `id` `txtSearchText` 的突出显示元素并在其中输入文本。

![导师连接](img/0277d9bf9e6150f2988d342014ea78d6.png)

上述元素的 `id` 选择器表达式应为 `#txtSearchText`。

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

`步骤 1` - 在创建 `node_modules` 文件夹的目录中创建一个新文件（`Puppeteer` 和 `Puppeteer` 核心的安装位置）。

`Puppeteer` 安装的详细信息将在 `Puppeteer` 安装章节中讨论。

右键单击创建 `node_modules` 文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

`步骤 2` - 输入文件名，例如 `testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

`步骤 3` - 在创建的 `testcase1.js` 文件中添加以下代码。

```
//Puppeteer library
const pt= require('puppeteer')
async function selectorId(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage();
   //launch URL
   await page.goto('https://www.tutorialspoint.com/tutor_connect/index.php')
   //identify element with id
   const f = await page.$("#txtSearchText")
   //enter text
   f.type("Puppeteer")
   //wait for sometime
   await page.waitForTimeout(4000)
   //browser close
   await browser.close()
}
selectorId()
```

`步骤 4` - 使用下面给出的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```