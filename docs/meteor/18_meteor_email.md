# 流星 - 电子邮件

* * *

当您需要从 Meteor App 发送电子邮件时使用此包。

## 第 1 步 - 添加包

打开命令提示符窗口并运行以下命令 -

```
C:\Users\username\Desktop\meteorApp>meteor add email

```

## 第 2 步 - Mailgun 帐户

我们需要[在这里](https://mailgun.com/signup)创建一个帐户。这是 Meteor 应用程序的默认电子邮件提供商。

登录后，打开**“域”**选项卡，然后单击**“域名”**下方的**沙箱 URL**。它将打开一个新页面，我们可以在其中找到**默认 SMTP 登录名**和**默认密码**。我们需要这两个来创建**MAIL_URL**环境变量。

 ******### 发电子邮件

要创建有效的**MAIL_URL，**只需插入您的 Mailgun 凭据来代替**YOUR_DEFAULT_SMTP_LOGIN**和**YOUR_DEFAULT_PASSWORD**。

```
if (Meteor.isServer) {

   Meteor.startup( function() {
      process.env.MAIL_URL = 
         "smtp://YOUR_DEFAULT_SMTP_LOGIN:YOUR_DEFAULT_PASSWORD@smtp.mailgun.org:587";

      Email.send({
         to: "toemailadress@email.com",
         from: "fromemailadress@email.com",
         subject: "Meteor Email",
         text: "The email content..."
      });
   });
}

```

当您运行该应用程序时，电子邮件将发送到您的地址。

![收到流星邮件](img/606143204e2c50f5b41d39d9ee28bb6e.png)******