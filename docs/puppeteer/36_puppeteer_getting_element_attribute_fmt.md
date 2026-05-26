# Puppeteer - 获取元素属性

我们可以使用 Puppeteer 获取元素的属性值。这些属性被添加到 HTML 标记内。它们用于描述元素的属性。属性及其值在键值对中定义。

让我们以具有以下属性的编辑框为例 -

![获取元素属性](img/136515b7f33845788b02485ae6aa4cb5.png)

这里，`input`是标记名。HTML 中的标签可能有属性，也可能没有。`type`、`class`、`name`、`id`等是该元素的属性。例如，在`id = gsc-i-id1`中，`=`左侧的文本是属性名称（即`id`），`=`右侧的文本是属性值（即`gsc-i-id1`）。

属性可以分配也可以不分配值。另外，如果分配了值，则应将其括在双引号或单引号中。属性的值由开发人员根据他的选择设置。

## 元素属性的方法

下面列出了获取元素属性的方法 -

### 获取属性()

此方法用于获取作为参数传递给此方法的属性值。

**句法**

语法如下 -

```
let v = await page.$eval("input", element=> element.getAttribute("class"))
```

### 元素.<属性名称>

**句法**

语法如下 -

```
let v = await page.$eval("input", element=> element.class)
```

### 元素.getProperty()

此方法用于获取作为参数传递给此方法的属性值。

语法如下 -

**句法**

```
const n = await page.$("#txt")
const t = await (await n.getProperty('textContent')).jsonValue()
```

在下图中，让我们识别突出显示的编辑框并获取其类属性 - `gsc-input`的值。

![类属性](img/fd2e7cf182d541f6efdb587711a63ea5.png)

首先，请按照《Puppeteer 基本测试》一章中的步骤 1 至 2 进行操作，如下所示 -

**步骤 1** - 在创建`node_modules`文件夹的目录中创建一个新文件（Puppeteer 和 Puppeteer 核心的安装位置）。

Puppeteer 安装的详细信息将在 Puppeteer 安装章节中讨论。

右键单击创建`node_modules`文件夹的文件夹，然后单击“新建文件”按钮。

![节点模块](img/7f9daccdae053dabe6ba404e6cb40b8e.png)

**步骤 2** - 输入文件名，例如`testcase1.js`。

![测试用例1.JS](img/9179cd961ae50f18611ac74efed962e6.png)

**步骤 3** - 在创建的`testcase1.js`文件中添加以下代码。

```
//Puppeteer library
const pt= require('puppeteer')
async function getElementAttribute(){
   //launch browser in headless mode
   const browser = await pt.launch()
   //browser new page
   const page = await browser.newPage()
   //launch URL
   await page.goto('https://www.tutorialspoint.com/index.htm')
   //identify element with id
   const n = await page.$("#gsc-i-id1")
   //get class attribute
   let v = await page.$eval("input", n => n.getAttribute("class"))
   console.log(v)
}
getElementAttribute()
```

**步骤 4** - 使用下面给出的命令执行代码 -

```
node <filename>
```

因此，在我们的示例中，我们将运行以下命令 -

```
node testcase1.js
```

![元素 GSC 输入](img/7026ff564335a2f48fe6ae4d20f1722f.png)

成功执行命令后，元素`gsc-input`的类属性值将打印在控制台中。