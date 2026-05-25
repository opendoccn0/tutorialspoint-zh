# 将 Lambda 函数与 Amazon Kinesis 结合使用

**AWS Kinesis**服务用于捕获/存储来自网站点击、日志、社交媒体源的实时跟踪数据。我们可以触发 AWS Lambda 对此日志执行额外处理。

## 必备条件

开始使用 Kinesis 和 AWS Lambda 的基本要求如下所示 -

*   创建具有所需权限的角色
*   在 Kinesis 中创建数据流
*   创建 AWS Lambda 函数。
*   将代码添加到 AWS Lambda
*   将数据添加到 Kinesis 数据流

## 例子

让我们来看一个示例，其中我们将触发 AWS Lambda 来处理来自 Kinesis 的数据流并发送包含收到的数据的邮件。

用于解释该过程的简单框图如下所示 -

![框图 Kinesis](img/37694798ab4293584084d1b8646d7098.png)

## 创建具有所需权限的角色

转到AWS控制台并创建角色。

![所需权限](img/e71219246a623cce367a6f70183dc5c4.png)

## 在 Kinesis 中创建数据流

转到AWS控制台并在kinesis中创建数据流。

![数据流](img/bc04b0bdcf774d24c913acd235ba861b.png)

如图所示，有 4 个选项。我们将在本例中创建数据流。

![创建数据流](img/137364e7a7502233fee4f13489150738.png)

单击**创建数据流**。在下面给出的 Kinesis 流名称中输入名称。

![创建 Kinesis 流](img/f3a2fb3e401a739f7d8cd2d5489cbaf0.png)

输入数据流的分片数量。

![预计数量](img/4cb91d374dc9cbb0ed687bec10d4d257.png)

分片的详细信息如下所示 -

![碎片](img/5d02bd0cd9122fa5950a061c833860a2.png)

输入名称并单击底部的**创建 Kinesis 流按钮。**

![运动流](img/1b15256640e2554e963eac133fafca9b.png)

请注意，流激活需要一定的时间。

## 创建 AWS Lambda 函数

转到 AWS 控制台并单击 Lambda。创建 AWS Lambda 函数，如图所示 -

![运动拉姆达](img/541d5da62f13c91f2153d3b9d5423126.png)

单击屏幕末尾的**创建功能按钮。**将 Kinesis 添加为 AWS Lambda 的触发器。

![运动触发器](img/b13e6860ad99bd184b033fffd544ff32.png)

将配置详细信息添加到 Kinesis 触发器 -

![配置 Kinesis](img/e673fcdaa25a6bb015232108836d4c42.png)

添加触发器，然后将代码添加到 AWS Lambda。

## 向 AWS Lambda 添加代码

为此，我们将使用`nodejs`作为运行时。一旦使用 kinesis 数据流触发 AWS Lambda，我们就会发送邮件。

```javascript
const aws = require("aws-sdk");
var ses = new aws.SES({
   region: 'us-east-1'
});
exports.handler = function(event, context, callback) {
   let payload = "";
   event.Records.forEach(function(record) {
      // Kinesis data is base64 encoded so decode here
      payload = new Buffer(record.kinesis.data, 'base64').toString('ascii');
      console.log('Decoded payload:', payload);
   });
   var eParams = {
      Destination: {
         ToAddresses: ["xxxxxxx@gmail.com"]
      },
      Message: {
         Body: {
            Text: {
               Data:payload
            }
         },
         Subject: {
            Data: "Kinesis data stream"
         }
      },
      Source: "cxxxxxxxxx@gmail.com"
   };    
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

`event`参数包含在 kinesis 数据流中输入的数据。一旦数据输入到 kinesis 数据流中，上述 aws lambda 代码就会被激活。

## 将数据添加到 Kinesis Data Stream

这里我们将使用 AWS CLI 添加 data kinesis 数据流，如下所示。为此，我们可以使用以下命令 -

```bash
aws kinesis put-record --stream-name kinesisdemo  --data "hello world" --partition-key "789675"
```

![数据运动](img/7729a846698e22ef7d4c5235a46599e2.png)

然后，AWS Lambda 被激活并发送邮件。

![激活邮件](img/6de0c6b0f9b7126fc3efdd0119bddd68.png)

![运动命令](img/0cc89fd6c2c08f34d48f07d51264e3c5.png) ![运动邮件](img/9566e631e098a1c093056c273ccc37b5.png)