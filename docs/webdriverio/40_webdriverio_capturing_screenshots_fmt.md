# WebdriverIO - 捕获屏幕截图

我们可以在使用 `saveScreenshot` 方法进行 WebdriverIO 中开发的自动化测试时捕获屏幕截图。如果我们遇到应用程序错误，通常会捕获屏幕截图。断言失败，等等。

## 句法

捕获屏幕截图的语法如下 -

```
browser.saveScreenshot("name along with path to store screenshot")
```

在这里，名称以及要保存屏幕截图的路径作为参数传递给该方法。在 WebdriverIO 中，我们无法选择捕获特定元素的屏幕截图。

首先，按照标题为“使用 WebdriverIO 的快乐路径流”一章中的步骤 1 到 5 进行操作，如下所示 -

**步骤 1** - 安装 NodeJS。有关如何执行此安装的详细信息，请参阅标题为 NodeJS 入门的章节。

**步骤 2** - 安装 NPM。有关如何执行此安装的详细信息，请参阅标题为“NPM 安装”的章节。

**步骤 3** - 安装 VS Code。有关如何执行此安装的详细信息，请参阅标题为 VS Code 安装的章节。

**步骤 4** - 创建配置文件。有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

**步骤 5** - 创建规格文件。有关如何执行此安装的详细信息，请参阅标题为“Mocha 安装”的章节。

**步骤 6** - 在创建的 Mocha 规范文件中添加以下代码。

```javascript
// test suite name
describe('Tutorialspoint application', function(){
   //test case
   it('Screenshot', function(){    
      // launch url
      browser.url('https://www.tutorialspoint.com/index.htm')  
      //identify element then enter text
      const e = $("#gsc-i-id1")
      e.setValue('WebdriverIO')
      //capture screenshot of page
      browser.saveScreenshot("screenshot.png")
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。您的计算机上将出现以下屏幕 -

![捕获屏幕截图](img/0d071c2846142df4948ad5e67129e940.png)

命令成功执行后，会在项目文件夹中生成一个名为截屏.png 的文件。它包含捕获的页面屏幕截图。