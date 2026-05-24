# 将 Lambda 函数与 Amazon S3 结合使用

* * *

Amazon S3 服务用于文件存储，您可以在其中上传或删除文件。当S3存储桶中有任何文件上传时，我们可以在S3上触发AWS Lambda。AWS Lambda 有一个处理程序函数，充当 AWS Lambda 函数的起点。处理程序具有事件的详细信息。在本章中，让我们看看当我们上传S3存储桶中的文件时，如何使用AWS S3触发AWS Lambda函数。

## 将 AWS Lambda 函数与 Amazon S3 结合使用的步骤

要开始将 AWS Lambda 与 Amazon S3 结合使用，我们需要以下内容 -

*   创建S3存储桶
*   创建有权使用 s3 和 lambda 的角色
*   创建 lambda 函数并添加 s3 作为触发器。

## 例子

让我们借助一个示例来了解这些步骤，该示例显示了 Amazon S3 和 AWS Lambda 之间的基本交互。

*   用户将在 Amazon S3 存储桶中上传文件

*   文件上传后，它将在后台触发 AWS Lambda 函数，该函数将以控制台消息的形式显示文件已上传的输出。

*   文件上传后，用户将能够在 Cloudwatch 日志中看到该消息。

解释示例流程的框图如下所示 -

![上传功能](img/19e9c35dc07b0cf89ac2a97e31366488.png)

## 创建S3存储桶

让我们首先使用下面给出的步骤在 AWS 控制台中创建一个 s3 存储桶 -

### 步骤1

转到 Amazon 服务并单击存储部分中的**S3**，如下图突出显示 -

![S3存储](img/60fb64423c2d97d891127b8ed8a990de.png)

### 第2步

单击 S3 存储并**创建存储桶**，用于存储上传的文件。

![文件已上传](img/a7dddb90c99d75c757f3e12ba4eefd4c.png)

### 步骤3

单击**“创建存储桶”**按钮后，您可以看到如下屏幕 -

![单击创建](img/d8ffe7772a9391079e4d89dba044818c.png)

### 步骤4

输入详细信息**存储桶名称，选择区域**并单击左下角的**创建按钮。**因此，我们创建了名称为：**workingwithlambdaands3 的**存储桶。

![选择地区](img/1a8d108bc65d517f773479c95c26da84.png)

### 步骤5

现在，单击存储桶名称，它会要求您上传文件，如下所示 -

![上传桶](img/2734954e5348e2b2e965ae37a85624bd.png)

这样，我们就完成了 S3 中的存储桶创建。

## 创建与 S3 和 Lambda 配合使用的角色

要创建适用于 S3 和 Lambda 的角色，请按照以下步骤操作 -

### 步骤1

转到 AWS 服务并选择 IAM，如下所示 -

![使用 S3](img/3d4d6c6290320efa53580b9fc44374cb.png)

### 第2步

现在，单击**IAM -> 角色，**如下所示 -

![我的角色](img/047c7045d00a013f8195a80356de3eec.png)

### 步骤3

现在，单击**创建角色**并选择将使用该角色的服务。选择 Lambda 并单击**权限**按钮。

![权限按钮](img/a6a0a94e2e2737e5fe823e83c8d6a5bb.png)

### 步骤4

从下面添加权限并单击**Review**。

![点击查看](img/7dcdf4483be491c222d6887c1f413c36.png)

### 步骤5

观察我们选择了以下权限 -

![遵循许可](img/6312f0ae42f8ba7af42d63afe6e94eb9.png)

请注意，我们选择的策略是**AmazonS3FullAccess、AWSLambdaFullAccess**和**CloudWatchFullAccess**。

### 步骤6

现在，输入角色名称、角色描述，然后单击底部的***创建角色按钮。***

![创建角色](img/99b4026e5921b2d122eee47cfbd2a167.png)

因此，我们名为**lambdawiths3service 的**角色就创建了。

## 创建 Lambda 函数并添加 S3 触发器

在本节中，让我们看看如何创建 Lambda 函数并向其添加 S3 触发器。为此，您必须遵循以下步骤 -

### 步骤1

转到 AWS 服务并选择 Lambda，如下所示 -

![选择拉姆达](img/e56d5cc71a527da7d836c289ed894790.png)

### 第2步

单击**Lambda并按照添加****Name**的过程进行操作。选择**运行时、角色**等并创建函数。我们创建的 Lambda 函数如下面的屏幕截图所示 -

![选择运行时](img/541df3418c026f0594ca4fe27941a22a.png)

### 步骤3

现在让我们添加 S3 触发器。

![添加S3](img/866778b79a709a114b380cd98ea3dfad.png)

### 步骤4

从上面选择触发器并添加详细信息，如下所示 -

![选择触发器](img/bd04bb96d20a743484931c750fc0977f.png)

### 步骤5

从存储桶下拉列表中选择创建的存储桶。事件类型具有以下详细信息 -

![铲斗下降](img/754c9109efb3d46daccd31068e107da7.png)

选择**“创建对象（全部）”**，因为我们需要在文件上传、删除等时触发 AWS Lambda。

### 步骤6

您可以添加前缀和文件模式，用于过滤添加的文件。例如，仅针对 .jpg 图像触发 lambda。我们暂时将其保留为空，因为我们需要为所有上传的文件触发 Lambda。单击**添加**按钮添加触发器。

![文件模式](img/5cb87fd58adb2547f8a8c974dfbbf023.png)

### 步骤7

您可以找到 Lambda 函数的触发器显示，如下所示 -

![触发显示](img/290f51626faf076d7f19897921d5c750.png)

让我们添加 aws lambda 函数的详细信息。这里，我们将使用在线编辑器添加我们的代码，并使用nodejs作为运行环境。

### 步骤8

要使用 AWS Lambda 触发 S3，我们必须在代码中使用 S3 事件，如下所示 -

```
exports.handler = function(event, context, callback) {
   console.log("Incoming Event: ", event);
   const bucket = event.Records[0].s3.bucket.name;
   const filename = decodeURIComponent(event.Records[0].s3.object.key.replace(/\+/g, ' '));
   const message = `File is uploaded in - ${bucket} -> ${filename}`;
   console.log(message);
   callback(null, message);
};

```

请注意，事件参数包含 S3event 的详细信息。我们已经控制台了当您在 S3bucket 中上传图像时将记录的存储桶名称和文件名。

### 步骤9

现在，让我们保存更改并使用 S3upload 测试 lambda 函数。以下是 AWS Lambda 中添加的代码详细信息 -

![代码详情](img/ad89825c24cd1876f6a46180efb0aecd.png)

### 步骤10

现在，让我们添加角色、内存和超时。

![内存超时](img/76f83f90e35d4e40aa3fe21039b9efb8.png)

### 第11步

现在，保存 Lambda 函数。从 Amazon 服务打开 S3 并打开我们之前创建的存储桶，即**workingwithlambdaands3**。

上传其中的图像，如下所示 -

![上传图片](img/c4fdc798b48f1cc4a5b7699917bfb0a0.png)

### 步骤12

单击**“上传”**按钮添加文件，如图所示 -

![点击上传](img/8f6e6fe33d92ed46a41cd7bf3b9c5f96.png)

### 步骤13

单击**添加文件**以添加文件。您还可以拖放文件。现在，单击**上传**按钮。

![添加文件](img/dcf5dd7cf05f54b5ffbd8d4c2b7f71ca.png)

因此，我们已在 S3 存储桶中上传了一张图像。

### 第14步

要查看触发器详细信息，请转到 AWS 服务并选择**CloudWatch**。打开 Lambda 函数的日志并使用以下代码 -

```
exports.handler = function(event, context, callback) {
   console.log("Incoming Event: ", event);
   const bucket = event.Records[0].s3.bucket.name;
   const filename = decodeURIComponent(event.Records[0].s3.object.key.replace(/\+/g, ' '));
   const message = `File is uploaded in - ${bucket} -> ${filename}`;
   console.log(message);
   callback(null, message);
};

```

您可以在 Cloudwatch 中观察到的输出如下所示 -

![观察Cloudwatch](img/02dd5ca9367118d88fd4dba45e1145cc.png)

当文件上传到 S3 存储桶中并且详细信息记录在 Cloudwatch 中时，AWS Lambda 函数将被触发，如下所示 -

![S3桶](img/a9ffedf36a53bbfaa45b29a18c1bda4d.png)