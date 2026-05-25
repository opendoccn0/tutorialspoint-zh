# WebdriverIO - ID 定位器

* * *

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以使用元素的 id 属性来识别它。与所有定位器相比，它是一个非常有用的定位器，可以加快自动化测试的执行速度。

在 WebdriverIO 代码中，我们可以选择按以下格式指定元素的 id 属性值 -

```
$('=#value of id attribute')

```

或者，我们可以将此表达式存储在变量中，如下所示 -

```
const p = $('=#value of id attribute')

```

让我们识别下图中突出显示的元素并单击它 -

![身份定位器](img/c7985f395a7fe3f0baac41850440d228.png)

上图中突出显示的链接具有标记名 - a 和 id 属性值 - redirect。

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
   it('Identify element with Id', function(){
      // launch url
      browser.url('https://the-internet.herokuapp.com/redirector')
      //identify element with id then click
      $("#redirect").click()
      //obtain page title
      console.log('Page title after click: ' + browser.getTitle())
   });
});

```

使用以下命令运行配置文件 - wdio.conf.js 文件 -

```
npx wdio run wdio.conf.js

```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![打印控制台](img/8f719fce7aff74c2eae27ce2cb3a6837.png)

命令执行成功后，控制台中会打印出点击“互联网”后的页面标题。