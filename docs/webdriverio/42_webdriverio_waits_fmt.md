# WebdriverIO - 等待

WebdriverIO 中的 `waitUnit` 方法是等待页面上的操作/元素的标准方法。它等待满足条件（真值）。

例如，我们经常等待文本出现在页面上。

## 句法

`waitUnit` 方法的语法如下 -

```
browser.waitUntil(condition, { timeout, timeoutMsg, interval })
```

这里，

*   `condition` = 等待的条件。
*   `timeout` 以毫秒为单位。默认值为 5000，是可选参数。
*   `timeoutMsg` 是超时时抛出的错误消息，为可选参数。
*   `interval` 是验证之间的间隔。默认值为 500，也是可选参数。

在下图中，让我们单击链接 - Team 并等待文本 - Team @ Tutorials Point 出现在页面上。

![等待单元方法](img/cb41dcad530c3e0dbb7ed8335efb56aa.png)

单击“团队”链接后，页面上会显示突出显示的消息。

![教程点](img/9396ffe21644b69dfbd8d6f55fa4fa68.png)

首先，按照标题为“使用 WebdriverIO 的快乐路径流”一章中的步骤 1 到 5 进行操作，如下所示 -

### 步骤 1

安装 NodeJS。有关如何执行此安装的详细信息，请参阅标题为 NodeJS 入门的章节。

### 步骤 2

安装 NPM。有关如何执行此安装的详细信息，请参阅标题为“NPM 安装”的章节。

### 步骤 3

安装 VS Code。有关如何执行此安装的详细信息，请参阅标题为 VS Code 安装的章节。

### 步骤 4

创建配置文件。有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

### 步骤 5

创建规格文件。有关如何执行此安装的详细信息，请参阅标题为“Mocha 安装”的章节。

### 步骤 6

在创建的 Mocha 规范文件中添加以下代码。

```javascript
// test suite name
describe('Tutorialspoint Application', function(){
   //test case
   it('Waits', function(){    
      // launch url
      browser.url('https://www.tutorialspoint.com/about/about_careers.htm')  
      //identify then click link - Team
      const p = $('=Team')
      p.click()
      //wait for text
      browser.waitUntil(
         () => $('<h1>').getText() === 'Team @ Tutorials Point', {
            timeout: 6000,
            timeoutMsg: 'expected text did not match'
         }
      );
      //identify required text
      const m = $('<h1>')
      console.log(m.getText())   
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```bash
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 `Wdio.conf.js` 文件的章节和标题为配置文件生成的章节中详细讨论。您的计算机上将出现以下屏幕 -

![等待屏幕](img/da9b751d419b3578edb36337633230f5.png)

成功执行该命令后，单击 Team 链接 - Team @ Tutorials Point 生成的文本将打印在控制台中。