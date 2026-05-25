# WebdriverIO - 滚动操作

* * *

我们可以通过使用WebdriverIO的scrollIntoView方法来执行滚动操作。此方法不接受任何参数，可以应用于浏览器对象或特定元素。

## 句法

语法如下 -

```
const p = $('#loc')
p.scrollIntoView()

```

或者，

```
browser.scrollIntoView()

```

在下图中，让我们滚动到页脚元素链接 - 帮助并单击它。

![滚动操作](img/7cdf51b1363cff9b5934f46abfa168ca.png)

首先，请按照标题为“使用 WebdriverIO 实现快乐路径流”一章中的步骤 1 到 5 进行操作。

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
   it('Scroll', function(){    
      // launch url
      browser.url('https://www.tutorialspoint.com/index.htm')  
      //identify element 
      const e = $("=Helping")
      //scroll to element
      e.scrollIntoView()
      e.click()
      //get page title
      console.log(browser.getTitle() + ' - Page time after click')
   });
});

```

使用以下命令运行配置文件 - wdio.conf.js 文件 -

```
npx wdio run wdio.conf.js 

```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![滚动操作屏幕](img/41e329ec9657297ecc79d6b074ea2684.png)

命令执行成功后，控制台会打印滚动后点击链接获得的页面标题 - 帮助教程点 - 教程点。