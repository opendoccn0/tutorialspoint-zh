# WebdriverIO - 浏览器导航命令

---

下面列出了 WebdriverIO 中使用的一些浏览器导航命令。

## `browser.navigateTo(URL)`

此命令用于导航到其 URL 作为参数传递的应用程序。

### 句法

语法如下：

```
browser.navigateTo('https://the-internet.herokuapp.com/redirector')
```

## `browser.back()`

此命令用于在浏览器历史记录中向后导航。

### 句法

语法如下：

```
browser.back()
```

## `browser.forward()`

此命令用于在浏览器历史记录中向前导航。

### 句法

语法如下：

```
browser.forward()
```

## `browser.refresh()`

该命令用于刷新当前网页。

### 句法

语法如下：

```
browser.refresh()
```

首先，按照标题为“使用 WebdriverIO 的快乐路径流”一章中的步骤 1 到 5 进行操作，如下所示：

### 步骤 1 - 安装 NodeJS

有关如何执行此安装的详细信息，请参阅标题为 `NodeJS` 入门的章节。

### 步骤 2 - 安装 NPM

有关如何执行此安装的详细信息，请参阅标题为“`NPM` 安装”的章节。

### 步骤 3 - 安装 VS Code

有关如何执行此安装的详细信息，请参阅标题为 `VS Code` 安装的章节。

### 步骤 4 - 创建配置文件

有关如何执行此安装的详细信息，请参阅标题为“配置文件生成”的章节。

### 步骤 5 - 创建规格文件

有关如何执行此安装的详细信息，请参阅标题为“`Mocha` 安装”的章节。

### 步骤 6 - 添加代码

在创建的 `Mocha` 规范文件中添加以下代码：

```
// test suite name
describe('Tutorialspoint application', function(){
   //test case
   it('Navigation', function(){    
      // launch url
      browser.url('https://www.tutorialspoint.com/about/about_careers.htm')
      // navigate to another url
      browser.navigateTo("https://www.tutorialspoint.com/codingground.htm")
      //navigate back in history  
      browser.back()
      //get title back in browser history
      console.log('Back in Browser history: ' + browser.getTitle())
      //navigate forward in history  
      browser.forward()
      //get title forward in browser history
      console.log('Forward in Browser history: ' + browser.getTitle())
      //refresh browser
      browser.refresh()
      //get title after refresh
      console.log('Page Title after refresh: ' + browser.getTitle())
   });
});
```

使用以下命令运行配置文件 - `wdio.conf.js` 文件：

```
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 `Wdio.conf.js` 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕：

![浏览器导航](img/cf950e4123cb781753763729b5114aaa.png)

命令成功执行后，将打印返回浏览器历史记录中获得的页面标题 - `About Careers at Tutorials Point - Tutorialspoint`。

然后，打印在浏览器历史记录中向前导航时获得的页面标题 - `免费在线 IDE 和终端`。

最后打印页面刷新后得到的页面标题——`Free Online IDE and Terminal`。