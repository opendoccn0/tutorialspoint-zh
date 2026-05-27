# WebdriverIO - CSS 定位器

* * *

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以为一个元素创建一个 css 来识别它。下面讨论创建 CSS 表达式的规则 -

CSS 的语法如下 -

```
tagname[attribute='value']
```

在这里，标记名是可选的。我们还可以专门使用 id 和 class 属性来创建 css 表达式。

对于id，css表达式的格式应该是`tagname#id`。例如，`input#txt` [这里input是标记名，txt是id属性的值]。

对于class，css表达式的格式应该是`tagname.class`。

例如，

```
input.cls-txt
```

这里，输入是标记名，`cls-txt` 是类属性的值。

在 WebdriverIO 代码中，我们可以按以下格式指定元素的 css 表达式 -

```
$('value of the css expression')
```

或者，我们可以将此表达式存储在变量中，如下所示 -

```
const p = $('value of the css expression')
```

让我们识别下图中突出显示的文本并获取其文本 -

![识别文本](img/d7eb7d10a91fe734545bb5c8cf2f0d07.png)

上面突出显示的元素的 css 应该是 `li.heading`。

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
   it('Identify element with CSS', function(){        
      // launch url
      browser.url('https://www.tutorialspoint.com/about/about_careers.htm')
      //identify element with CSS then obtain text
      console.log($("li.heading").getText() + " - is the text.")
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 `Wdio.conf.js` 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![讨论细节](img/3ea1f81683a5409a7cfa03fec34fa7f1.png)

命令成功执行后，元素的文本 - About Tutorialspoint 将打印在控制台中。