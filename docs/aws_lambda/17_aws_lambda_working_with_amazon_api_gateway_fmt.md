# 使用 Amazon API Gateway

可以在`HTTPS` URL上调用 AWS Lambda 函数。可以通过 `GET`、`POST`、`PUT` 来完成。当调用 `HTTPS` URL 时，也可以触发 AWS Lambda 函数，并且可以在 AWS Lambda 内部使用`get`/`post`传递到 `HTTPS` 的数据，以用于插入 DynamoDB 或发送邮件等。

本章详细讨论了使用 AWS Lambda 和 API Gateway 所涉及的各种流程。

## 涉及的流程

以下是使用 AWS Lambda 和 API Gateway 所涉及的流程：

*   创建 IAM 角色以获得权限
*   创建 AWS Lambda 函数
*   创建 API 网关
*   将 Lambda 函数链接到 API 网关
*   将数据传递到 API 网关

这里给出了解释 API 网关和 AWS Lambda 工作原理的基本图：

![涉及的流程](img/2deae1bdc63056eb3e16889a1cc1b4e6.png)

本章将通过相关屏幕截图进一步详细解释这些过程。

## 创建 IAM 角色以获得权限

从如下所示的 Amazon 服务中，选择 IAM 用于创建 Lambda 函数使用的角色。

![创建IAM](img/f014abf70c12aa91fa8457ce7f5a0eec.png)

转到 IAM 并从左侧部分选择**角色**，如下所示：

![仪表板菜单](img/c807ed1885bb3a1619912ca3aa0279e6.png)

单击为 Lambda 函数**创建角色**。

![其他资源](img/08592c5c15daef0927fd3e291342cdc1.png)

选择 Lambda 并单击底部的**权限**。选择 API 网关和 Lambda 所需的权限。

![选择类型](img/28f5b37ebdffb5a166cc8ac97c1f1119.png)

在搜索中搜索 API 网关，它会列出所有相关权限。这里我们选择了对 API 网关的完全访问，如下所示：

![附加权限](img/7b857774a4a664f14b5188053abbe337.png)

现在，搜索 API 网关，它会列出所有相关权限。这里我们选择了对 API 网关的完全访问，如下所示：

![API网关](img/6b37edf30f0a4284c6264f1bf7a57b81.png)

您还必须对策略重复相同的过程。

![政策](img/31c1db2cd4d6f03a93f80ccf144336ee.png)

选择完必要的策略后，单击**“审核”**进行下一步。根据您的选择输入角色名称，如下所示：

![审查](img/aa1a34e7abe40c75ddfa84fa6d9a49d8.png)

它显示附加到角色的策略。单击**创建角色**，我们就完成了角色创建，可以继续使用 Lambda 函数。

## 创建 AWS Lambda 函数

转到 AWS 服务并单击 Lambda 服务以创建用于将其与 API 网关连接的函数。

![计算](img/72e3b365e8163c733083a2cf40396b81.png)

Lambda 函数的 UI 屏幕如下所示。单击**创建函数**按钮继续创建 Lambda 函数。

![用户界面屏幕](img/4da192dba50a97d1af3b803cc830e4c2.png)

输入函数的名称并选择我们上面创建的现有角色。

![输入名字](img/c510d46d4a7c6daed461ca9d4744759c.png)

它会闪烁一条消息，表明名称为 `lambdawithapigateway` 的函数已成功创建。

![Lambda网关](img/9d8761cbfe06a7ec096bc729c34a5e56.png)

注意，这里我们将使用 `nodejs` 运行时来编写代码。带有 `helloworld` 消息的 AWS 代码如下所示：

![环境](img/fc5d0f22de8ab224bbcaa92ee428bd74.png)

AWS Lambda 代码位于 `index.js` 文件中。称为 `handler` 的函数具有参数，即 `events`、`context` 和 `callback`。

`callback` 函数主要有错误和成功消息。请注意，这里我们没有任何与错误相关的代码，因此传递了 `null`，成功消息是 `来自 lambda 的 HelloWorld`。

最后，保存添加的更改，然后让我们继续将 Lambda 函数添加到 API 网关。

## 创建 API 网关

登录您的 AWS 帐户并打开 API Gateway，如下所示：

![内容交付](img/de6ed7e9dc9ba1af60413512d4460dd7.png)

单击 API 网关，它将引导您进入可以创建新 API 网关的屏幕。

![亚马逊网关](img/158d0250ea642ed20db17a5a9cbc887f.png)

单击**创建 API** 并添加详细信息，如下所示：

![创建新的](img/633a096482ed88241c1707eec645c5af.png)

单击屏幕右侧的**“创建 API”**按钮。这将在屏幕左侧显示新创建的 API。

![创建新的API](img/fc60809e9c53cc7595be856fcc115a70.png)

单击**操作**下拉列表可为 API 创建新资源。

![操作下拉菜单](img/dda5396d206a13d0a68e3c5c682ee445.png)

现在，创建一个新资源，如下所示：

![资源组](img/defafee93141d2c54c55e79212829a3d.png)

输入**资源名称**，如下所示。您将看到最后创建的 URL 中输入的资源名称。单击**创建资源**，您将在屏幕上看到它，如下所示：

![子资源](img/ddaf940bfc666512adae8c8554857f9b.png)

![资源服务](img/49f7b5631c7113d41ca666fe24b42dc4.png)

将 `GET`/`POST` 方法添加到创建的资源中，如下所示。从**“操作”**下拉列表中选择方法。

![获取方法](img/204f2a03c393998b01fba60f4fd3e441.png)

单击 `GET` 方法将该方法添加到 API。

![API方法](img/02512f2cbd7c66596a9ceafeff247410.png)

下一步是集成，将其与 Lambda 函数集成。现在向其中添加 Lambda 函数，如下所示：

![获取设置](img/21833c2d82c9cddfa35642bdba77e7ec.png)

## 将 Lambda 函数链接到 API 网关

选择之前创建的 Lambda 函数。

![你好设置](img/b9c4abe3806ddf9dd2075c52c86119c5.png)

保存更改，您可以看到一个请求许可的对话框，如下所示：

![添加权限](img/2870cb6faeb5041b52a9bea869ae46ed.png)

单击**“确定”**获得权限。这是 API 网关 HTTP 请求和 Lambda 函数之间的执行详细信息：

![方法执行](img/087ba40e329d13425545d3d6d5b98ba1.png)

现在，让我们部署 API 网关更改。为此，我们需要从**操作**下拉列表中选择**部署 API**，如下所示：

![部署API](img/399ec00b298b4113ccc8f279941176f4.png)

选择**部署 API**。它将询问部署状态。从 Deployment stage 下拉列表中选择 `New Stage` 并将阶段名称添加为 `Production`。

![选择部署](img/c5627954158473b70cebce9556c4e5c6.png)

单击**“部署”**按钮，它会将您重定向到如下所示的 URL：

![单击部署](img/7f080a7c97e37ab631b29f5ca09700a9.png)

从左侧选择 `GET` 方法来获取 URL。在新选项卡中打开 URL 以查看来自 Lambda 函数的消息。

![选择获取](img/51481ce6cbbbb1239ba3f8e7a6e35f33.png)

这是使用 AWS Lambda 和 AWS API Gateway 的基本示例。在上面的示例中，我们在 Lambda 函数中对消息进行了硬编码。

现在，让我们从 API 网关获取消息详细信息。如果必须从不同的域调用 HTTPS 调用，例如对 API 的 AJAX 调用，我们需要为创建的 API 网关启用 CORS。

选择为 API 创建的资源，然后单击**“操作”**下拉列表：

![你好方法](img/46986c3054c87f78dd545feb40bf7ff0.png)

现在，**启用 CORS** 将打开以下屏幕：

![启用 Cors](img/fb3df3574bc4397c564d456dc86ef955.png)

您可以使用几种方法来启用 CORS。`Access-Control-Allow-Origin` 标记为 `*`，这意味着它将允许从任何域的 API 网关获取内容。

您还可以指定要与 API 配合使用的域名。单击**启用 CORS 并替换现有 CORS 标头**按钮，它将显示确认消息，如下所示：

![符合方法](img/ed27248d2302a74ff5e1ceed3c4bcc11.png)

单击**是，替换现有值**按钮以启用它。启用 `CORS` 屏幕如下所示：

![替换现有值](img/d7c3f31290f50567a077c4a1f8bb12d7.png)

## 将数据传递到 API 网关

打开在 API 网关 `displayhelloworld` 中创建的 API，如下所示：

![传递数据](img/cd75be40c591f3cdddc9f25f655352fa.png)

单击**集成请求**发送数据，如下所示：

![整合请求](img/d134db9f563d9053b3c99ffda056a97d.png)

选择 `Body Mapping Templates` 并将本示例的 `Content-Type` 添加为 `application/json`。单击添加的内容类型添加详细信息，如下所示：

![身体测绘](img/a5d7942b55fec2da5a7ca593560921ea.png)

现在，添加 JSON 格式的模板，如下所示：

![杰森](img/5f7e8303fc3ddf7d8802d8ecc2164cf6.png)

请注意，我们已将消息作为参数从 API Gateway 获取数据并与 AWS Lambda 共享。获取详细信息的语法如上所示。

现在，部署 API 以使更改在 API 网关 URL 上可用。为此，我们需要更改 Lambda 函数以根据 API 网关 URL 显示数据。Lambda 函数的代码如下。请注意，我们从事件中获取消息并传递给回调。

```
exports.handler = (event, context, callback) => {
   let message = event.message;
   callback(null, message);
};
```

现在，将更改保存在 Lambda 中并点击 URL 以查看更改。观察下面给出的屏幕截图：

![观察截图](img/5c7014cb9d3ee9b1bbf0005faadccf3b.png)

单击如下所示的 URL：

```
https://rw2ek1xung.execute-api.us-east-1.amazonaws.com/prod/hello?message=hello%20from%20api%20gateway
```

请注意，这里我们将消息作为查询字符串传递到 GET URL。然后您可以观察输出，如下所示：

![传递消息](img/5b122ff9cddf0cc62beb46e9da21bcb5.png)

它从 URL 读取发送到消息的详细信息，并将其显示在浏览器中。