# 流星 - 账户

* * *

该软件包允许完整的用户身份验证功能。您可以通过在命令提示符窗口中运行以下代码来添加它。

```
C:\Users\username\Desktop\meteorApp>meteor add accounts-password

```

## 认证示例

此示例将显示基本身份验证。我们将创建**注册、登录**和**主页**模板。如果存在**当前用户**（如果用户已成功注册或登录），则会显示**主页模板。**如果没有**currentUser**，则**注册**和**登录**模板将可见。

### 流星App.html

```
<head>
   <title>meteorApp</title>
</head>

<body>
   {{#if currentUser}}
      {{> home}}
      {{else}}
      {{> register}}
      {{> login}}
   {{/if}}
</body>

<template name = "register">
   <h2>REGISTER:</h2>
   <form>
      <input type = "email" name = "registerEmail"><br>
      <input type = "password" name = "registerPassword"><br>
      <input type = "submit" value = "Register"><br>
   </form>
</template>

<template name = "login">
   <h2>LOGIN:</h2>
   <form>
      <input type = "email" name = "loginEmail"><br>
      <input type = "password" name="loginPassword"><br>
      <input type = "submit" value = "Login"><br>
   </form>
</template>

<template name = "home">
   <p>You're logged in.</p>
   <button class = "logout">Logout</button>
</template>

```

首先，我们需要创建一个**注册**事件。该函数将读取寄存器输入，创建一个新用户，并将其存储到数据库中。

第二个事件是**登录**。这次，该函数将从**登录**模板中读取输入，如果电子邮件和密码有效则登录用户，如果无效则返回错误。

最后，一旦单击按钮，**注销**事件将用于注销用户。

### 流星App.js

```
if (Meteor.isClient) {

   Template.register.events({
      'submit form': function(event) {
         event.preventDefault();

         var registerData = {
            email: event.target.registerEmail.value,
            password: event.target.registerPassword.value
         }

         Accounts.createUser(registerData, function(error) {

            if (Meteor.user()) {
               console.log(Meteor.userId());
            } else {
               console.log("ERROR: " + error.reason);
            }
         });
      }
   });

   Template.login.events({

      'submit form': function(event) {
         event.preventDefault();
         var myEmail = event.target.loginEmail.value;
         var myPassword = event.target.loginPassword.value;

         Meteor.loginWithPassword(myEmail, myPassword, function(error) {

            if (Meteor.user()) {
               console.log(Meteor.userId());
            } else {
               console.log("ERROR: " + error.reason);
            }
         });
      }
   });

   Template.home.events({

      'click .logout': function(event) {
         event.preventDefault();

         Meteor.logout(function(error) {

            if(error) {
               console.log("ERROR: " + error.reason);
            }
         });
      }
   });
}

```

应用程序启动后，我们将看到以下页面。

![流星账户启动](img/89ee5c4dbb5392a7931b349963aa02c0.png)

**在注册表**中输入电子邮件和密码后，我们可以注册并登录新用户。我们将看到控制台记录了用户**ID**并且呈现了**主页模板。**

![流星账户注册](img/515ff21c08e976519208c66fa10a1ace.png)

登录事件将检查数据库并登录用户，如果电子邮件和密码正确**。**如果没有，控制台将记录错误。

![Meteor 账户登录错误](img/d009875e13ce24add64d045fb6296cf6.png)

如果用户单击**“注销”**按钮，应用程序将注销用户并显示**注册**和**登录**模板。