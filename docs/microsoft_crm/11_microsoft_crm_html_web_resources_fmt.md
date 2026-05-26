# HTML 网络资源

***

在本章中，我们将了解 Microsoft Dynamics CRM 中的各种 Web 资源。

## HTML网络资源的应用

CRM 中的 `HTML Web` 资源可以包含可在浏览器上呈现的任何 HTML 内容。考虑以下您想要使用 `HTML Web` 资源的场景 -

*   您有一个要在 CRM 屏幕内显示的静态 HTML 页面。
*   您有一个自定义 HTML 页面，需要一些输入参数并根据这些输入参数进行呈现。例如，假设您正在从外部 API 或 Web 服务获取信息，并且您希望在 CRM 中显示该信息。
*   您希望以与标准 CRM UI 不同的外观和风格显示一些信息。
*   您有一个自定义 `ASPX` 页面（CRM 应用程序外部），该页面根据输入参数进行呈现。由于 CRM 不允许您拥有 `ASPX Web` 资源，因此您可以创建 `HTML Web` 资源并从此 HTML 页面调用外部 `ASPX` 页面。

## HTML 网络资源示例

我们将创建一个非常简单的 `HTML Web` 资源，它将显示自定义文本“欢迎来到 TutorialsPoint”。请注意，这是一个非常简单的 `HTML Web` 资源示例。实际上，`HTML Web` 资源会比这更复杂。

**步骤 1** - 创建一个名为`exampleHTMLWebResource.html`的 HTML 文件并复制以下代码。

```html
<!DOCTYPE html> 
<html lang = "en" xmlns = "http://www.w3.org/1999/xhtml"> 
   <head> 
      <meta charset = "utf-8"/> 
      <title>Welcome to Tutorials Point</title> 
   </head>

<body> 
      <h1>Welcome to Tutorials Point. This is an example of HTML Web Resource.</h1> 
   </body> 
</html>
```

**步骤 2** - 首先，我们将创建一个新的 Web 资源，然后在联系表单上引用它。打开`DefaultSolution`并从左侧面板导航到`WebResources`选项卡。单击`新建`。

![HTML Web 资源步骤 2](img/3bbce63b81ddc0fea117852fdb068f8d.png)

**步骤 3** - 它将打开一个新的 Web 资源窗口。输入以下屏幕截图中所示的详细信息，然后浏览我们在步骤 1 中创建的 HTML 文件。单击`保存并发布`。关上窗户。

![HTML Web 资源步骤 3](img/58e444163e400fcda71844a3bbdab27e.png)

**步骤 4** - 您将看到新的 Web 资源添加到 Web 资源网格中。

![HTML Web 资源第 4 步](img/71a3bc165c4a885b220168da042ff7b8.png)

**步骤 5** - 现在通过`设置` → `自定义` → `自定义系统` → `联系人` → `主表单`打开联系表单。选择“联系信息”部分，然后从顶部功能区栏切换到`插入`选项卡。单击`Web 资源`。

![HTML Web 资源第 5 步](img/65c1a96c4a9b9dcccb821ed4a7a67b41.png)

**步骤 6** - 它将打开`添加 Web 资源`窗口。单击此窗口中的`Web 资源查找`，这将打开`Web 资源查找记录`窗口。搜索您刚刚创建的 Web 资源 (`new_sampleHTMLWebResource`)，从网格中选择它并单击`添加`。

![HTML Web 资源第 6 步](img/875a37eda4ed068772cd250608c5656a.png)

**步骤 7** - 返回`添加 Web 资源`，输入名称和标签，如以下屏幕截图所示，然后单击`确定`。关上窗户。

![HTML Web 资源第 7 步](img/9a26905e70f157668252f4af72923081.png)

您将看到添加在`地址`字段下方的 HTML Web 资源。

![HTML Web 资源第 8 步](img/3b982e7e9dca78d6d00289841d0f1a5c.png)

**步骤 8** - 要对此进行测试，请打开任何联系人记录，您将看到其中显示的 HTML Web 资源内容。

![HTML Web 资源步骤 9](img/afee93c5b822efd7e985f175a0816107.png)

### HTML Web 资源的限制

*   不支持在 `HTML Web` 资源中使用服务器端代码的方式。
*   `HTML Web` 资源只能接受有限数量的参数。要在数据参数中传递多个值，您必须对参数进行编码，包括另一端的解码逻辑。