# 将 Lambda 函数与 Amazon DynamoDB 结合使用

* * *

当数据添加到表中、更新或删除时，DynamoDB 可以触发 AWS Lambda。在本章中，我们将研究一个简单的示例，该示例将向 DynamoDB 表和 AWS Lambda 添加项目，AWS Lambda 将读取数据并发送包含添加数据的邮件。

## 必备条件

要使用 Amazon DB 和 AWS Lambda，我们需要按照以下步骤操作 -

*   在 DynamoDB 中创建带有主键的表

*   创建一个有权使用 DynamoDB 和 AWS Lambda 的角色。

*   在 AWS Lambda 中创建函数

*   AWS Lambda 触发器发送邮件

*   在 DynamoDB 中添加数据

让我们详细讨论每个步骤。

## 例子

我们将研究以下示例，该示例显示 DynamoDB 和 AWS Lambda 之间的基本交互。这个例子将帮助您理解以下操作 -

*   在 Dynamodb 表中创建名为 customer 的表以及如何在该表中输入数据。

*   输入数据后触发 AWS Lambda 函数并使用 Amazon SES 服务发送邮件。

解释示例流程的基本框图如下所示 -

![框图](img/db21355509f5aa600a460ca4502fd04a.png)

## 在 DynamoDB 中使用主键创建表

登录AWS控制台。转到 AWS 服务并选择 DynamoDB，如下所示。选择 DynamoDB。

![Dynamodb](img/99a8df1cbd6a3de947306868e663e712.png)

DynamoDB 显示的选项如下所示 -

![Dynamodb 选项](img/9aafb9cf22759907efa8592628005bce.png)

现在，单击**“创建表”**以创建表，如图所示。我们将该表命名为**customer**，该表的主键为**cust_id**。单击***“创建”***按钮将表添加到 dynamodb。

![创建Dynamodb](img/bfdad20a03487addb8cf7b763d4bbcf1.png)

创建的表如下所示 -

![表详情](img/ee800a1ed7fc71e1eccd9be13e124b93.png)

我们可以将项目添加到创建的表中，如下所示 -

![最近的警报](img/8ad65a586599acd1cc841a631abfd608.png)

单击**项目**，然后单击**创建项目**按钮，如图所示 -

![创建项目](img/21f2915bb76a9a6c1f5d88430c788360.png)

![创建项目2](img/186c22ddce184fe48bdbb35f2c22ed81.png)

### 创建具有使用 DynamoDB 和 AWS Lambda 权限的角色

要创建角色，请转到 AWS 服务并单击 IAM。

![创建角色](img/bdf418c311c57b4015a7da2bd662cd8d.png)

让我们创建一个仅用于之前创建的 DynamoDB 表的策略 -

![创建策略发电机](img/0cd06ef13bc01e0bfe7f2501d8fd03a8.png)

现在，选择一个**服务**。请注意，我们选择的服务是**DynamoDB**。对于**操作，**我们采取了所有**Dynamodb**操作，即访问列表、读取和写入。对于**资源**，我们将选择表资源类型操作。当您单击它时，您可以看到如下屏幕 -

![Dynamodb 操作](img/1b461aa9f10a92582c84dfaeb779c68a.png)

现在，选择**表**并向其中**添加 ARN，如图所示。**我们将从创建的**客户表**中获取**ARN**详细信息，如下所示 -

**![表已创建](img/e43bcc7d413f91179b6ff8d6e93a34bb.png)

在此处输入**arn**详细信息 -

![指定 Arn](img/346bbe31f04942d7b5cee2ddff772ec2.png)

单击**“添加”**按钮保存更改。完成后，**单击查看策略**。输入政策名称、描述等，如下所示 -

![添加按钮](img/1962567726c3d83ff9e6ccdfa5c389d1.png)

单击**创建策略**以保存它。将策略添加到要创建的角色中。从左侧选择**角色并输入详细信息。**

![创建角色](img/cc55ac5542753cfae7bdaa6270099de4.png)

请注意，添加的策略是**newpolicyfordynamdb、awslambdafullaccess、cloudwatchfullaccess**和**amazonsesfullaccess**。添加角色并将在创建 AWS Lambda 函数时使用它。

## 在 AWS Lambda 中创建函数

因此，我们创建了名为**newlambdafordynmodb**的 Lambda 函数，如图所示。

![新拉姆达](img/bf82956d845631c7a10e91fcb16233fc.png)

现在，让我们将 DynamodDB 触发器添加到创建的 AWS Lambda。我们将使用的运行时是 Node.js。

![设计师触发器](img/f6959668ac83591f5b95427764c3b0c8.png)

您可以在 Dynamodb 触发器中找到要为 AWS Lambda 配置的以下详细信息 -

![发电机触发器](img/0671cd9778c0a2591b76d3f44b93ee5b.png)

现在，只需单击**添加**即可将触发器添加到 AWS Lambda。

## AWS Lambda 触发器发送邮件

当数据插入 AWS Lambda 时，AWS Lambda 将被触发。事件参数将插入 dynamodb 数据。这将从事件中读取数据并发送电子邮件。

### 发送电子邮件

要发送电子邮件，您需要按照以下步骤操作 -

### 步骤1

转到 AWS 服务并选择 SES（简单电子邮件服务）。验证我们需要发送电子邮件的电子邮件地址，如图所示 -

![验证邮件](img/d8d344f76e92475a531274da30b2f27f.png)

### 第2步

单击按钮**“验证新电子邮件地址”**以添加电子邮件地址。

![验证新电子邮件](img/d17a0d2b16815c087e83283cfc491f44.png)

### 步骤3

输入电子邮件地址以进行验证。该邮箱地址会收到亚马逊发来的激活邮件，需要点击。激活完成后，电子邮件 ID 将通过验证并可用于 AWS 服务。

### 步骤4

下面给出了从事件中读取数据并发送电子邮件的 AWS Lambda 代码 -

```
var aws = require('aws-sdk');
var ses = new aws.SES({
   region: 'us-east-1'
});
exports.handler = function(event, context, callback) {
   console.log(event);
   let tabledetails = JSON.parse(JSON.stringify(event.Records[0].dynamodb));
   console.log(tabledetails.NewImage.address.S);
   let customerid = tabledetails.NewImage.cust_id.S;
   let name = tabledetails.NewImage.name.S;
   let address = tabledetails.NewImage.address.S;

   var eParams = {
      Destination: {
         ToAddresses: ["xxxxx@gmail.com"]
      },
      Message: {
         Body: {
            Text: {
               Data: "The data added is as follows:\n CustomerId:"+customerid+"\n Name:"+name+"\nAddress:"+address
            }
         },
         Subject: {
            Data: "Data Inserted in Dynamodb table customer"
         }
      },
      Source: "xxxxx@gmail.com"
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
}

```

现在，将 Lambda 函数和数据保存在 DynamoDB 表中。

## 在 DynamoDB 中添加数据

使用以下顺序在 DynamoDB 中添加数据。

### 步骤1

转到在 Dynamodb 中创建的表**customer**。

![客户创建](img/57029ae8394cdfd9bf329bc399491a81.png)

### 第2步

单击**创建项目**。

![创建项目 Dynamo](img/b2422d63a27e1eb3577f36cf02292aa9.png)

### 步骤3

单击**“保存”**按钮并检查 AWS Lambda 中提供的电子邮件 ID，以查看邮件是否已由 AWS Lambda 发送。

![邮箱](img/03136b2ab1f29a46209fe16d7167935b.png)**