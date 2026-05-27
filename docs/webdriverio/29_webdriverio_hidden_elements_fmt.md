# WebdriverIO - 隐藏元素

WebdriverIO 可以处理隐藏元素。有时，只有将鼠标悬停在主菜单上时才会显示子菜单。这些子菜单最初是通过 CSS 属性`display:none`隐藏的。

在下图中，将鼠标悬停在“登录”菜单上时，将显示“登录”按钮。

![隐藏元素](img/a816619398d952ea3b3c51010c479d6f.png)

将鼠标移出“登录”菜单后，“登录”按钮将被隐藏。

![登录按钮](img/bcd9a8a3fd923eac5021f401d3ab18cd.png)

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
   it('Invisible Element', function(){    
      // launch url
      browser.url('https://www.amazon.com/')  
      //identify element then hover mouse
      const e = $("#nav-link-accountList")
      e.moveTo()
      browser.pause(2000)
      //click on hidden element
      $('=Sign in').click()
      //get page title
      console.log(browser.getTitle() + ' - Page title after click')
   });
});
```

使用以下命令运行配置文件`wdio.conf.js`文件 -

```bash
npx wdio run wdio.conf.js
```

有关如何创建配置文件的详细信息将在标题为 Wdio.conf.js 文件的章节和标题为配置文件生成的章节中详细讨论。

您的计算机上将出现以下屏幕 -

![隐藏元素配置](img/a7b4324949d68b5e3681d3e407b4acda.png)

该命令成功执行后，通过单击隐藏的登录按钮 - Amazon Sign-In 获得的页面标题将打印在控制台中。