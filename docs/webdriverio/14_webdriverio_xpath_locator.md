# WebdriverIO - Xpath 定位器

* * *

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以为元素创建一个 xpath 来识别它。下面讨论创建 xpath 表达式的规则 -

xpath的语法是

```
//tagname[@attribute='value']

```

在这里，标记名是可选的。

例如，

```
//img[@alt='tutorialspoint']

```

让我们看看突出显示的链接 - Home 的 html 代码。您的计算机上将出现以下屏幕 -

![家](img/694951c81d0e069d2115eb2b44855123.png)

元素 Home 的 xpath 应如下 -

```
//a[@title='TutorialsPoint - Home']. 

```

您的计算机上将出现以下屏幕 -

![X路径](img/004d77afca28babf3be998896866b97a.png)

在 WebdriverIO 代码中，我们可以按以下格式指定元素的 xpath 表达式 -

```
$('value of the xpath expression')

```

或者，我们可以将此表达式存储在变量中 -

```
const p = $('value of the xpath expression')

```

让我们识别下图中突出显示的文本并获取其文本 -

![元素](img/cbf89d82b5fe74f54d4ac30e6156ba44.png)

上面突出显示的元素的 xpath 应如下所示 -

```
//li[@class='heading']

```

首先，按照标题为“使用 WebdriverIO 的快乐路径流”一章中的步骤 1 到 5 进行操作，如下所示 -

**步骤 1** - 安装 NodeJS。有关如何执行此安装的详细信息，请参阅标题为 NodeJS 入门的章节。

**步骤 2** - 安装 NPM。有关如何执行此安装的详细信息，请参阅标题为“NPM 安装”的章节。

**步骤 3** - 安装 VS Code。有关如何执行此安装的详细信息，请参阅标题为 VS Code 安装的章节。

**步骤 4** - 创建配置文件。有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

**步骤 5** - 创建规格文件。有关如何执行此安装的详细信息，请参阅标题为“Mocha 安装”的章节。

**步骤 6** - 在创建的 Mocha 规范文件中添加以下代码。

```
// test suite name
describe('Tutorialspoint application', function(){
   //test case
   it('Identify element with Xpath', function(){        
      // launch url
      browser.url('https://www.tutorialspoint.com/about/about_careers.htm')
      //identify element with xpath then obtain text
      console.log($("//li[@class='heading']").getText() + " - is the text.")
   });
});

```

使用以下命令运行配置文件 - wdio.conf.js 文件 -

```
npx wdio run wdio.conf.js. 

```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论

您的计算机上将出现以下屏幕 -

![文件生成](img/2e6fda9808c77d4d764f6a173519de8f.png)

命令成功执行后，元素的文本 - About Tutorialspoint 将打印在控制台中。

## 带文本的 Xpath 定位器

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

我们可以为元素创建一个 xpath 来识别它。但是，在某些情况下，没有可用于唯一标识元素的 HTML 属性或标记名。

在这种情况下，我们可以使用 text 函数借助页面上可见的文本为元素创建 xpath。文本函数区分大小写。

下面讨论创建具有可见文本的 xpath 表达式的规则 -

xpath 的语法如下 -

```
//tagname[text()='displayed text']. 

```

例如，

```
//li[text()='WebdriverIO']

```

让我们借助 xpath 中可见文本来识别下图中突出显示的元素 -

![突出显示的元素](img/8427a6a4a7e623f781e2b4fa49b513e0.png)

使用 text() 函数的上述突出显示元素的 xpath 应如下所示 -

```
//li[text()='About Tutorialspoint'] 

```

首先，请按照“使用 WebdriverIO 的快乐路径流程”一章中的步骤 1 至 5 进行操作，如下所示 -

**步骤 1** - 安装 NodeJS。有关如何执行此安装的详细信息，请参阅标题为 NodeJS 入门的章节。

**步骤 2** - 安装 NPM。有关如何执行此安装的详细信息，请参阅标题为“NPM 安装”的章节。

**步骤 3** - 安装 VS Code。有关如何执行此安装的详细信息，请参阅标题为 VS Code 安装的章节。

**步骤 4** - 创建配置文件。有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

**步骤 5** - 创建规格文件。有关如何执行此安装的详细信息，请参阅标题为“Mocha 安装”的章节。

**步骤 6** - 在创建的 Mocha 规范文件中添加以下代码。

```
// test suite name
describe('Tutorialspoint application', function(){
   //test case
   it('Identify element with Xpath - text()', function(){
      // launch url
      browser.url('https://www.tutorialspoint.com/about/about_careers.htm')
      //identify element with xpath - visible text then obtain text
      console.log($("//li[text()='About Tutorialspoint']").getText() + " - is the text.")
   });
});

```

使用以下命令运行配置文件 - wdio.conf.js 文件 -

```
npx wdio run wdio.conf.js. 

```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![运行配置](img/e6f4090613e5d508ae7005887c7a598e.png)

命令成功执行后，元素的文本 - About Tutorialspoint 将打印在控制台中。