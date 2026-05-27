# WebdriverIO - 框架

html 代码中的框架由`frames/iframe`标签表示。WebdriverIO可以通过从主页切换到框架来处理框架。

**框架方法**

使用框架的一些方法如下 -

### `browser.switchToFrame('<框架 ID/索引/定位器>')`

该方法用于将焦点从主页切换到框架。帧 ID、索引或定位器作为参数传递给此方法。

## 句法

语法如下 -

```
browser.switchToWindow(x)
```

要将焦点从框架切换到主页面，我们必须将`null`作为参数传递给`browser.switchToFrame`方法。

让我们看看框架内元素的 html 代码并获取其中的文本 - BOTTOM。

![框架](img/c54105d552e73c9cf2da7257c4bc7165.png)

上图中突出显示的标记名是`frame`，其`name`属性的值为`frame-bottom`。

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
   it('Frames', function(){    
      // launch url
      browser.url('https://the-internet.herokuapp.com/nested_frames')  
      //switch to frame
      browser.switchToFrame($("frame[name='frame-bottom']"))
      //identify element with tagname
      const p = $('<body>')
      //get text inside frame
      console.log(p.getText() + ' - Text inside frame')   
      //switch to main page
      browser.switchToFrame(null)           
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件 -

```
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![框屏](img/7b989c43a77a3f3ba20c76f0a99379da.png)

命令成功执行后，框架内的文本 - BOTTOM 将打印在控制台中。