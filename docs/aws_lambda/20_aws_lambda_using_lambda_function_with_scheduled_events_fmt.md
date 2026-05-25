# 将 Lambda 函数与计划事件结合使用

计划的事件应该根据规则集定期发生。计划事件用于在 CloudWatch 服务中定义的时间间隔后执行 Lambda 函数。它们最适合与 AWS Lambda 一起处理 cron 作业。本章将通过简单的示例解释如何使用计划事件和 AWS Lambda 每 5 分钟发送一次邮件。

## 必备条件

将 Lambda 函数与计划事件结合使用的要求如下 -
*   使用 `AWS SES` 验证电子邮件 ID
*   创建角色以使用 `AWS SES`、`Cloudwatch` 和 `AWS Lambda`
*   创建 `Lambda` 函数来发送电子邮件
*   为来自 `AWS CloudWatch` 的计划事件添加规则

## 例子

我们要考虑的示例会将 `CloudWatch` 事件添加到 `AWS Lambda` 函数。`Cloudwatch` 将根据附加的时间模式触发 `AWS Lambda`。例如，在下面的示例中，我们使用 5 分钟作为触发器。这意味着每隔 5 分钟，`AWS Lambda` 将被触发一次，并且 `AWS Lambda` 将在触发时发送邮件。

其基本框图如下所示 -

![基本框图](img/ca9567144e42407d2bcd75f0a05405db.png)

## 使用 AWS SES 验证电子邮件 ID

登录 `AWS` 并转到 `AWS SES` 服务，如下所示 -

![客户参与](img/bce3065720e9180fb221b6290f2be87b.png)

现在，单击`简单电子邮件`服务，如图所示 -

![简单的电子邮件](img/3b223cd17818bb8258b4cfc75e96a026.png)

单击左侧的`电子邮件地址`，如图所示 -

![电子邮件地址](img/acdbb10728d0834eb4bd48c0b26248c7.png)

它显示一个按钮`验证新电子邮件地址`。点击它。

![确认电子邮件地址](img/f7c127a992fc0f442b0f303b8968a1ea.png)

输入您要验证的`电子邮件地址`。单击`验证此电子邮件地址`按钮。您将通过该电子邮件 ID 收到来自 `AWS` 的邮件，电子邮件主题为：Amazon Web Services – 美国东部（弗吉尼亚北部）地区的电子邮件地址验证请求

单击邮件中提供的链接以验证电子邮件地址。验证后，它将显示电子邮件 ID，如下所示 -

![显示电子邮件](img/a4c81c2ebfb3d191354be4399f779516.png)

## 创建角色以使用 AWS SES、Cloudwatch 和 AWS Lambda

您还可以创建一个角色来授予使用服务的权限。为此，请转到 `IAM` 并选择角色。添加所需的策略并创建角色。请注意，此处创建的角色是`带有 lambda 的事件`。

![与 Lambda 的活动](img/6b852164ec6db8782b5fbbce8722ab39.png)

## 创建 Lambda 函数来发送电子邮件

您必须按照以下步骤使用运行时作为 `NodeJS` 创建 `Lambda` 函数。

![Lambda 事件电子邮件](img/a1d8588d670f851b8a1230b8e918a93a.png)

现在，向 `Lambda` 添加触发器，如下所示 -

![添加触发器 Lambda](img/346f318cd74f2ecdc7655c9529c6468a.png)

将详细信息添加到`CloudWatch Events 触发器`，如下所示 -

![云观察活动](img/3b8fa83d0cdaaad5c3717b0f540dc090.png)

请注意，根据创建的规则触发器，该事件将每 5 分钟触发一次。

用于发送电子邮件的 `Lambda` 代码如下 -

```javascript
var aws = require('aws-sdk');
var ses = new aws.SES({
   region: 'us-east-1'
});
exports.handler = function(event, context, callback) {
   var eParams = {
      Destination: {
         ToAddresses: ["xxxxxxxt12@gmail.com"]
      },
      Message: {
         Body: {
            Text: {
               Data: "this mail comes from aws lambda event scheduling"
            }
         },
         Subject: {
            Data: "Event scheduling from aws lambda"
         }
      },
      Source: "coxxxxxx@gmail.com"
   };
   console.log('===SENDING EMAIL===');
   var email = ses.sendEmail(eParams, function(err, data) {
      if (err) console.log(err);
      else {
         console.log("===EMAIL SENT===");
         console.log("EMAIL CODE END");
         console.log('EMAIL: ', email);
         context.succeed(event);
         callback(null, "email is send");
      }
   });
};
```

现在，我们需要 `AWS SES` 服务。您可以使用如下所示的代码添加它 -

```javascript
var aws = require('aws-sdk');
var ses = new aws.SES({
   region: 'us-east-1'
});
```

为了从`nodejs`发送邮件，我们创建了`eParams`对象，其中包含`示例邮件`、`邮件 ID`和`消息正文`等详细信息，如下所示 -

```javascript
var eParams = {
   Destination: {
      ToAddresses: ["xxxxxxxx12@gmail.com"]
   },
   Message: {
      Body: {
         Text: {
            Data: "this mail comes from aws lambda event scheduling"
         }
      },
      Subject: {
         Data: "Event scheduling from aws lambda"
      }
   },
   Source: "coxxxxxx@gmail.com"
};
```

发送电子邮件的 `Lambda` 代码如下 -

```javascript
var email = ses.sendEmail(eParams, function(err, data) {
   if (err) console.log(err);
   else {
      console.log("===EMAIL SENT===");
      console.log("EMAIL CODE END");
      console.log('EMAIL: ', email);
      context.succeed(event);
      callback(null, "email is send");
   }
});
```

现在，让我们保存此 `Lambda` 函数并检查邮件的电子邮件 ID。下面显示的屏幕截图显示，每 5 分钟就会从 `AWS Lambda` 发送一次邮件。

![活动安排](img/fd96126123286753f39a1250f45a12a4.png)