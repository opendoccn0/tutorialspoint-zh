# Flex - 部署应用程序

本教程将向您解释如何创建应用程序`war`文件以及如何将其部署到 Apache Tomcat Web 服务器根目录中。

如果您理解这个简单的示例，那么您还可以按照相同的步骤部署复杂的 Flex 应用程序。

让我们按照以下步骤创建 Flex 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 在`package com.tutorialspoint.client`下创建一个名为`HelloWorld`的项目，如**Flex - 创建应用程序**一章中所述。 |
| 2 | 按如下所述修改`HelloWorld.mxml`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |

按照下面给出的步骤创建 Flex 应用程序的发布版本，然后将其部署到 tomcat 服务器 -

第一步是使用 Flash Builder IDE 创建发布版本。使用选项`File > Export > Flash Builder > Release Build`启动发布构建向导。

![发布构建向导](img/c33890099bd14ddbbeb3a494411c32db.png)

使用向导窗口选择项目为`HelloWorld`，如下所示。

![发布构建向导1](img/59a9703b0823d97d4ab1e7d4ca7d42a3.png)

保留其他默认值，然后单击“完成”按钮。现在，Flash Builder 将创建一个包含项目发布版本的`bin-release`文件夹。

现在我们的发布版本已准备就绪，让我们按照以下步骤部署 Flex 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 以`HelloWorld.war`文件的形式压缩应用程序`bin-release`文件夹的内容，并将其部署到 Apache Tomcat Webserver 中。 |
| 2 | 使用适当的 URL 启动您的 Web 应用程序，如下面最后一步中所述。 |

以下是修改后的 mxml 文件`com.tutorialspoint/HelloWorld.mxml`的内容。

```xml
<?xml version = "1.0" encoding = "utf-8"?>
<s:Application xmlns:fx = "http://ns.adobe.com/mxml/2009" 
   xmlns:s = "library://ns.adobe.com/flex/spark" 
   xmlns:mx = "library://ns.adobe.com/flex/mx"
   width = "100%" height = "100%"
   minWidth = "500" minHeight = "500" 
   initialize = "application_initializeHandler(event)">

<fx:Style source = "/com/tutorialspoint/client/Style.css" />
   <fx:Script>
      <![CDATA[
         import mx.controls.Alert;
         import mx.events.FlexEvent;
         protected function btnClickMe_clickHandler(event:MouseEvent):void {
            Alert.show("Hello World!");				
         }

         protected function application_initializeHandler(event:FlexEvent):void {
            lblHeader.text = "My Hello World Application";				
         }
      ]]>
   </fx:Script>

   <s:BorderContainer width = "500" height = "500" id = "mainContainer" 
      styleName = "container">
      <s:VGroup width = "100%" height = "100%" gap = "50" horizontalAlign = "center" 
         verticalAlign = "middle">
         <s:Label id = "lblHeader" fontSize = "40" color = "0x777777" 
            styleName = "heading" />
         <s:Button label = "Click Me!" id = "btnClickMe" 
            click = "btnClickMe_clickHandler(event)" styleName = "button" />
      </s:VGroup>	
   </s:BorderContainer>	
</s:Application>
```

准备好完成所有更改后，让我们在正常模式下编译并运行应用程序，就像我们在[Flex - 创建应用程序](/flex/flex_create_application.htm)一章中所做的那样。如果您的应用程序一切正常，那么它将产生以下结果：[在线尝试](/flex/samples/CreateApplication.html)

![弹性申请结果](img/c3f49706025728a98725e7870624bd6f.png)

## 创建 WAR 文件

现在我们的应用程序运行良好，我们准备将其导出为 war 文件。请按照以下步骤操作 -

*   进入项目的`bin-release`目录`C:\workspace\HelloWorld\bin-release`。
*   选择`bin-release`目录中可用的所有文件和文件夹。
*   将所有选定的文件和文件夹压缩到名为`HelloWorld.zip`的文件中。
*   将`HelloWorld.zip`重命名为`HelloWorld.war`。

## 部署 WAR 文件

停止 tomcat 服务器。

*   将`HelloWorld.war`文件复制到 tomcat 安装目录 > `webapps`文件夹中。
*   启动 tomcat 服务器。
*   查看`webapps`目录，应该有一个创建的文件夹`HelloWorld`。
*   现在`HelloWorld.war`已成功部署在 Tomcat Web 服务器根目录中。

## 运行应用程序

在网络浏览器中输入 URL -

`http://localhost:8080/HelloWorld/HelloWorld.html` 启动应用程序。

服务器名称 (`localhost`) 和端口 (`8080`) 可能会根据您的 tomcat 配置而有所不同。

![Flex 申请结果1](img/f808f7c1b74fb6693c1511c56e856dd7.png)