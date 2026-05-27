# WebdriverIO - 警报

WebdriverIO 能够处理警报。

## 警报方法

下面列出了一些使用警报的方法 -

### `browser.isAlertOpen()`

该方法用于验证页面中是否有警报。如果警报存在，则返回 true，否则返回 false。

**句法**

语法如下 -

```
browser.isAlertOpen()
```

### `browser.getAlertText()`

此方法用于获取警报中存在的文本。

**句法**

语法如下 -

```
browser.getAlertText()
```

### `browser.acceptAlert()`

该方法用于接受警报。

**句法**

语法如下 -

```
browser.acceptAlert()
```

### `browser.dismissAlert()`

此方法用于消除警报。

**句法**

语法如下 -

```
browser.dismissAlert()
```

在下图中，单击“Click for JS Alert”时，将显示一个警报。让我们获取警报上的文本。

![警报](img/8e0770bb9559eb4b1307cbbfa1e836f9.png)

首先，按照标题为“使用 WebdriverIO 的快乐路径流”一章中的步骤 1 到 5 进行操作，如下所示 -

**步骤 1** - 安装 `NodeJS`。有关如何执行此安装的详细信息，请参阅标题为 NodeJS 入门的章节。

**步骤 2** - 安装 `NPM`。有关如何执行此安装的详细信息，请参阅标题为“NPM 安装”的章节。

**步骤 3** - 安装 `VS Code`。有关如何执行此安装的详细信息，请参阅标题为 `VS Code` 安装的章节。

**步骤 4** - 创建配置文件。有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

**步骤 5** - 创建规格文件。有关如何执行此安装的详细信息，请参阅标题为“Mocha 安装”的章节。

**步骤 6** - 在创建的 `Mocha` 规范文件中添加以下代码。

```javascript
// test suite name
describe('Tutorialspoint application', function(){
   //test case
   it('Alerts', function(){    
      // launch url
      browser.url('https://the-internet.herokuapp.com/javascript_alerts')  
      //identify element with xpath then click
      $("//*[text()='Click for JS Prompt']").click()
      //check if Alert is open
      console.log(browser.isAlertOpen())   
      //get Alert Text
      console.log(browser.getAlertText() + ' - Alert Text') 
      //accept Alert
      browser.acceptAlert()
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```bash
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 `Wdio.conf.js` 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![警报屏幕](img/ccbfd7c3fec4e6c6d19410afc1e209d0.png)

命令成功执行后，第一个 `true` 会打印在控制台中，因为它是由 `browser.isAlertOpen()` 方法返回的。然后控制台中会打印出`Alert文本 - I am a JS 提示`。