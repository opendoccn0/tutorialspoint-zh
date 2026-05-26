# 使用 Robot Framework 测试登录页面

通过机器人框架，到目前为止我们已经了解了以下内容：

*   导入库
*   使用变量
*   创建自定义关键字
*   如何编写测试用例
*   如何创建安装程序和拆卸
*   如何执行测试用例
*   如何使用数据驱动的测试用例

我们将使用上述所有功能，并在本章中使用它来测试登录页面。我们有一个登录页面，其中包含电子邮件 ID 和密码。当您输入正确的电子邮件 ID 和密码后，您将被重定向到欢迎页面。如果用户输入无效的电子邮件 ID 或密码，页面将重定向到错误页面。

以下屏幕截图显示了登录页面：

![登录页面](img/802bce08e3d27d9f84e3a2ac961f03e6.png)

## HTML 代码

```html
<html>
   <head>
      <title>Login Page</title>
   </head>
   <body>
      <script type="text/javascript">
         function wsSubmit() {
            if (document.getElementById("email").value == "admin@gmail.com" && document.getElementById("passwd").value == "admin") {
               location.href = "http://localhost/robotframework/success.html";
            } else {
               location.href = "http://localhost/robotframework/loginfailed.html";
            }
         }
      </script>
      <div id="formdet">
         Email : <input type="text" id="email" value="" id="email" /><br/><br/>
         Password : <input type="password" id="passwd" value="" /><br/><br/>
         <input type="submit" id="btnsubmit" value="Submit" onClick="wsSubmit();"/>
      </div>
   </body>
</html>
```

当电子邮件 ID 或密码无效时，会出现以下屏幕：

![登录密码页面](img/82bd1b13bc3f18afbc31e30996419d51.png)

### HTML 代码

```html
<html>
   <head> 
      <title>Login Failed</title>
   </head>
   <body>
      <div id="loginfailed">
         <h1>Login Failed</h1>
      </div>
   </body>
</html>
```

当电子邮件 ID 和密码均有效时，将出现以下屏幕：

![电子邮件密码页面](img/895e71380208e546deed585c9e83a0f8.png)

### HTML 代码

```html
<html>
   <head>
      <title>Login Successful</title>
   </head>
   <body>
      <div id="loginfailed">
         <h1>Login Successful</h1>
      </div>
   </body>
</html>
```

现在我们将为上面的测试页面编写测试用例。首先，我们将首先运行命令来打开 Ride。

### 命令

```
ride.py
```

完成后，我们将开始项目设置，如下所示：

![项目设置](img/dba799c5f1aa2663cbd71ecdb605f148.png)

单击“新建项目”并输入项目名称。

![命名项目设置](img/d21bf78ddc7f0f939797e7a8475efbd3.png)

我们将项目的类型保存为目录。该项目的名称是 `testlogin`。

单击“确定”保存项目。

现在，我们将在项目内创建测试套件。

![测试套件](img/fc8c799b3aabca35a77232dcf72c4f66.png)

单击“新建套件”，它将显示如下所示的屏幕：

![展示套件](img/a9b5a25100e04bfd1fc96240d910ed4c.png)

单击“确定”保存测试套件。我们需要导入 Selenium 库，因为我们将使用浏览器。

将库导入主项目以及创建的测试套件中。

![创建套件](img/6725941f5c2666270d35e57c410a638a.png)

单击“库”，如上面的屏幕截图所示。单击“库”后，将出现以下屏幕。

![屏幕套件](img/34e5ecf5a7dc0bdf537866549898b8e9.png)

单击“确定”保存项目的库。

为项目保存库后，它将在设置中显示该库：

![设置套件](img/34dd278b33df27f9778aba47c78b4a2a.png)

对创建的测试套件重复相同的步骤。

这是为测试套件添加的库：

![图书馆套房](img/734dddcc108779920655b8681607246c.png)

现在在主项目中，我们将创建一个安装和拆卸。我们想在 Chrome 浏览器中打开登录页面并最大化窗口。在拆卸过程中，我们将关闭浏览器。

对于设置，我们将创建一个名为 `Open Login Page` 的用户定义关键字。该关键字将采用 2 个参数：登录页面 URL 和浏览器名称。

现在，我们需要 2 个标量变量来帮助我们存储值——`url` 和浏览器名称。

在 `ride` 中，创建2个变量 `${loginpage}` 和 `${browser}`，如下所示：

`${loginpage}`

![登录页面](img/2a51c488e2312929dbc1e5fac72a1184.png)

`${browser}`

![浏览器](img/1bd6f457ecbf695a2f782b1bbff22b0a.png)

保存两个变量。

变量将显示在您的项目下，如下所示：

![显示的变量](img/dd5119c0de26f3fc6c4559272a2d5be8.png)

现在，我们将为主项目添加设置和拆卸。

单击左侧的项目。在设置中，单击套件设置。

![套件设置](img/d5242827946c4bb4bee48d99b49b7795.png)

![套件设置](img/6a7e978e0ce61bec622d87762621df1c.png)

我们创建了使用用户关键字 `Open Login Page` 以及参数 `${loginpage}` 和 `${browser}` 的设置。

单击“确定”保存设置。

现在，我们必须创建用户定义的关键字 `Open Login Page`，具体操作如下：

右键单击该项目，然后单击 `New User Keyword`：

![新用户关键字项目](img/2b6d26da8dddc9d5ff96c66743f82f54.png)

单击 `New User Keyword` 后，将出现以下屏幕：

![出现新用户关键字](img/cf7e6f06ee597092ff21a699496f7400.png)

这里关键字有 2 个参数 - `${loginpage}` 和 `${browser}`。单击“确定”保存用户关键字。

![新用户关键字参数](img/749b86f1dd2775a733ff470c5404fc2a.png)

现在我们需要输入库关键字，这将打开 URL。

![新用户关键词库](img/33748ae9052a46144e0fb548a7c890e2.png)

`Open Login Page` 用户定义的关键字具有以下详细信息：

```
*** Keywords ***
Open Login Page
   [Arguments] ${loginpage} ${browser}
   Open Browser ${loginpage} ${browser}
   Maximize Browser Window
   Title Should Be Login Page
```

现在，我们将为套件创建 `Suite Teardown`。

![套件拆解](img/86b67d15dc7cbe35ed8a00dc2b68343f.png)

单击“编辑套件拆解”并输入详细信息：

![套件拆解细节](img/ceabc8a287e82c144855bae306f197fa.png)

对于套件拆解，我们直接使用 `library` 关键字，这将关闭浏览器。单击“确定”保存套件拆解。

现在，单击我们创建的 `Testlogin Suite`。

![套件拆解登录](img/3e27b4b64c2f14f9fb7b38f4c8329383.png)

现在让我们为测试套件创建一个设置 - `Test Setup`。需要首先执行此设置。

单击测试设置的编辑并输入详细信息。

![套件拆解设置](img/e81856154d9697db67f49da70c262e65.png)

对于测试设置，我们创建了名为 `Login Page Display` 的用户定义关键字，它将采用 `${loginpage}` 参数，如上面的屏幕截图所示。

单击“确定”保存测试设置。

![套件拆解保存](img/246445328d8cf0e1c62120912dd8b3c3.png)

现在，我们需要创建用户关键字 `Login Page Display`。

右键单击测试套件，然后单击 `New User Keyword`，如下所示：

![套件拆解点击](img/69d8ef4df7d8527f4b75e3c750f87aad.png)

新用户关键字将显示如下所示的屏幕：

![套件拆解展示](img/6ecc8e48757669fdb353eca3f32148c0.png)

单击“确定”保存关键字。

现在让我们输入用户关键字 `Login Page Display` 所需的关键字。

![登录页面显示](img/27acf24e02021d41b22d4d417691d75e.png)

这里我们要进入 `Login Page` 并检查页面标题是否与给定的值匹配。

现在，我们将向测试套件添加模板并创建数据驱动的测试用例。

要创建模板，请单击套件，然后单击右侧的测试模板编辑。

![数据驱动的测试用例](img/755c37e21ca8c961e3f65a85c2d9cd33.png)

您将被引导至以下屏幕：

![数据驱动导向](img/65e60b1f5bad6631a290417c964e5d03.png)

`Test Login` 又是一个用户定义的关键字。单击“确定”保存模板。

在创建 `Test Login` 关键字之前，我们需要一些标量变量。标量变量将包含电子邮件 ID、密码、成功页面、失败页面等详细信息。

我们将为测试套件创建标量变量，如下所示：

![测试套件的标量变量](img/78949cb32895b3b570a91d0ec214ffe4.png)

我们创建了 `email`、`password`、`successpage` 和 `failpage` 标量变量，如上面的屏幕截图所示。

现在，我们将创建 `Test Login` 用户定义的关键字。右键单击测试套件，然后单击“新用户关键字”。

![创建测试登录](img/520dd7164adac3e1581db44f2b1d841c.png)

单击“确定”保存关键字。

以下屏幕截图显示了为 `Test Login` 输入的关键字：

![截图测试登录](img/9803c499260e567c2e8ff80b028d46fc.png)

`Enter Email`、`Enter Password`、`Submit Details` 和 `Login Should Fail` 是用户定义的关键字，其定义如下：

![登录应该失败](img/79f6ff6d90509a4ee823b978cebdb944.png)

### Enter Email

![输入电子邮件](img/f3d19c3de02a87323ca7b4fdac260a28.png)

### Enter Password

![输入密码](img/da5c3793c5742fcfc2ebdfa13ea3e0ba.png)

### Submit Details

![提交详细信息](img/a125caf86702c0c27c8655e971c95765.png)

### Login Should Fail

![登录应该失败](img/fd2ab0aad99fcf94810d424abc22e429.png)

现在，我们将编写测试用例，它将不同的电子邮件 ID 和密码详细信息添加到创建的模板中。

以下是测试用例列表：

![密码详情](img/d2155697f23478a725c5bb126929255d.png)

### 无效的电子邮件 ID 测试用例

![不合规电邮](img/687e180b653aea8c2829e757b3faedc3.png)

电子邮件以值 `abcd@gmail.com` 传递，`${password}` 是存储在变量中的密码。

### 无效的密码

![无效的密码](img/8602f082b2c965ffebd102dca13e31a9.png)

### 电子邮件 ID 和密码无效

![无效密码](img/b8381eacdfea05d949d392e6f401eb2e.png)

### 电子邮件 ID 为空

![电子邮件 ID 为空](img/06299277444aa810cacdc98745303226.png)

### 密码为空

![电子邮件 ID 为空](img/1393599ea4c47568c888128072c60ea4.png)

### 空电子邮件和密码

![空电子邮件 ID](img/6508a6a35aa8dd6b4d79ff9e6c03f166.png)

现在，我们已经完成了测试用例并且可以运行相同的测试用例。

转到“运行”选项卡并单击“开始”以执行测试用例。

![运行选项卡执行](img/3f0c8d83a57a9ec9e63c9b50de009476.png)

以下是测试用例的日志消息 -

```
20181027 18:11:40.353 : INFO : Opening browser 'chrome' to base url '
http://localhost/robotframework/login.html'.
20181027 18:11:45.960 : INFO : Page title is 'Login Page'.
Starting test: Testlogin.Testlogin Suite.Invalid EmailId
20181027 18:11:45.991 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:46.169 : INFO : Page title is 'Login Page'.
20181027 18:11:46.180 : INFO : Typing text 'abcd@gmail.com' into text field 'email'.
20181027 18:11:46.706 : INFO : Typing text 'admin' into text field 'passwd'.
20181027 18:11:47.075 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:47.565 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:47.584 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Invalid EmailId

Starting test: Testlogin.Testlogin Suite.Invalid Password
20181027 18:11:47.600 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:47.767 : INFO : Page title is 'Login Page'.
20181027 18:11:47.783 : INFO : Typing text 'admin@gmail.com' into text field 'email'.
20181027 18:11:48.342 : INFO : Typing text 'invalid' into text field 'passwd'.
20181027 18:11:48.701 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:49.035 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:49.051 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Invalid Password

Starting test: Testlogin.Testlogin Suite.Invalid EmailId And Password
20181027 18:11:49.054 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:49.213 : INFO : Page title is 'Login Page'.
20181027 18:11:49.221 : INFO : Typing text 'invalid' into text field 'email'.
20181027 18:11:49.555 : INFO : Typing text 'invalid' into text field 'passwd'.
20181027 18:11:49.883 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:50.162 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:50.176 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Invalid EmailId And Password

Starting test: Testlogin.Testlogin Suite.Empty Emailid
20181027 18:11:50.188 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:50.302 : INFO : Page title is 'Login Page'.
20181027 18:11:50.306 : INFO : Typing text '' into text field 'email'.
20181027 18:11:50.486 : INFO : Typing text 'admin' into text field 'passwd'.
20181027 18:11:50.693 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:50.935 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:50.958 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Empty Emailid

Starting test: Testlogin.Testlogin Suite.Empty Password
20181027 18:11:50.958 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:51.063 : INFO : Page title is 'Login Page'.
20181027 18:11:51.071 : INFO : Typing text 'admin@gmail.com' into text field 'email'.
20181027 18:11:51.367 : INFO : Typing text '' into text field 'passwd'.
20181027 18:11:51.561 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:51.796 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:51.808 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Empty Password

Starting test: Testlogin.Testlogin Suite.Empty Email And Password
20181027 18:11:51.811 : INFO : Opening url 'http://localhost/robotframework/login.html'
20181027 18:11:51.908 : INFO : Page title is 'Login Page'.
20181027 18:11:51.916 : INFO : Typing text '' into text field 'email'.
20181027 18:11:52.049 : INFO : Typing text '' into text field 'passwd'.
20181027 18:11:52.193 : INFO : Clicking button 'btnsubmit'.
20181027 18:11:52.419 : INFO : Current location is 'http://localhost/robotframework/loginfailed.html'.
20181027 18:11:52.432 : INFO : Page title is 'Login Failed'.
Ending test: Testlogin.Testlogin Suite.Empty Email And Password
```

## 结论

我们在这里看到了如何使用不同的输入测试登录页面，这将验证登录是否正常工作。日志部分给出了执行过程的详细信息。