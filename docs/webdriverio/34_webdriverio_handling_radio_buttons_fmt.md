# WebdriverIO - 处理单选按钮

我们可以处理 UI 中的单选按钮，同时使用 WebdriverIO 进行自动化测试。单选按钮在 html 代码中以标记名作为输入、类型为单选进行标识。

您的计算机上将出现以下屏幕 -

![手柄收音机](img/07fffd9db0cf62c7c941e575b75d6f19.png)

## 单选按钮的方法

使用单选按钮的一些方法如下 -

### click()

它用于选择单选按钮。

**语法**

语法如下 -

```javascript
const l = $('.rad')
l.click()
```

### isSelected()

它用于检查是否选择了无线电类型的元素。它返回一个布尔值（如果选择则返回 `true`，如果未选择则返回 `false`）。

**语法**

语法如下 -

```javascript
const l = $('.rad')
l.isSelected()
```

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
   it('Radio Button', function(){    
   // launch url
   browser.url('https://www.tutorialspoint.com/selenium/selenium_automation_practice.htm')
      //identify radio button with CSS then click
      const p = $("input[value='1']") 
      p.click()
      //verify if selected 
      console.log(p.isSelected())
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```bash
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![处理单选按钮](img/81e80e5723180f42e0bf9e7735bb05ce.png)

命令执行成功后，布尔值将打印在控制台中。这是由 `isSelected()` 函数返回的，当在上一步中选择单选按钮时，该函数返回 `true`。