# JSF-AJAX

AJAX 代表异步 JavaScript 和 Xml。

Ajax是一种使用JavaScript的HTTPXMLObject向服务器发送数据并从服务器异步接收数据的技术。因此，使用 Ajax 技术，JavaScript 代码与服务器交换数据，更新网页的部分内容，而无需重新加载整个页面。

JSF 为 ajax 调用提供了出色的支持。它提供了`f:ajax`标签来处理ajax调用。

## JSF标签

```
<f:ajax execute = "input-component-name" render = "output-component-name" />
```

## 标签属性

| 序列号 | 属性及描述 |
| --- | --- |
| 1 | `残疾人`如果为 true，Ajax Behave将应用于任何父组件或子组件。如果为 false，Ajax Behave将被禁用。 |
| 2 | `事件`将调用 Ajax 请求的事件，例如“click”、“change”、“blur”、“keypress”等。 |
| 3 | `执行`应包含在 Ajax 请求中的组件 ID 的空格分隔列表。 |
| 4 | `即时`如果“true”Behave从此Behave生成的事件在“应用请求值”阶段广播。否则，事件将在调用应用程序阶段广播。 |
| 5 | `聆听者`Ajax 请求期间要调用的支持 bean 中的方法的 EL 表达式。 |
| 6 | `错误`如果 Ajax 请求期间出现错误，将调用 JavaScript 回调函数的名称。 |
| 7 | `奥尼文特`将调用以处理 UI 事件的 JavaScript 回调函数的名称。 |
| 8 | `使成为`以空格分隔的组件 ID 列表，将在 Ajax 请求后更新。 |

## 应用示例

让我们创建一个测试 JSF 应用程序来测试 JSF 中的自定义组件。

| 步 | 描述 |
| --- | --- |
| 1 | 按照*JSF - 第一个应用程序章节中的说明，在`com.tutorialspoint.test`包下创建一个名为`helloworld`的项目。 |
| 2 | 如下所述修改`UserData.java`文件。 |
| 3 | 按如下所述修改`home.xhtml`。其余文件保持不变。 |
| 4 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |
| 5 | 最后，以war文件的形式构建应用程序并将其部署在Apache Tomcat Web服务器中。 |
| 6 | 使用适当的 URL 启动您的 Web 应用程序，如下面最后一步中所述。 |

### 用户数据.java

```
package com.tutorialspoint.test;

import java.io.Serializable;

import javax.faces.bean.ManagedBean;
import javax.faces.bean.SessionScoped;

@ManagedBean(name = "userData", eager = true)
@SessionScoped
public class UserData implements Serializable {
   private static final long serialVersionUID = 1L;
   private String name;

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }

   public String getWelcomeMessage() {
      return "Hello " + name;
   }
}
```

### 首页.xhtml

```
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns = "http://www.w3.org/1999/xhtml"
   xmlns:h = "http://java.sun.com/jsf/html"
   xmlns:f = "http://java.sun.com/jsf/core"
   xmlns:tp = "http://java.sun.com/jsf/composite/tutorialspoint">

   <h:head>
      <title>JSF tutorial</title>
   </h:head>

   <h:body>
      <h2>Ajax Example</h2>

      <h:form>
         <h:inputText id = "inputName" value = "#{userData.name}"></h:inputText>
         <h:commandButton value = "Show Message">
            <f:ajax execute = "inputName" render = "outputMessage" />
         </h:commandButton>
         <h2><h:outputText id = "outputMessage"
            value = "#{userData.welcomeMessage != null ?
            userData.welcomeMessage : ''}"
         /></h2>
      </h:form>
   </h:body>
</html>
```

准备好完成所有更改后，让我们像在 JSF - 第一个应用程序章节中所做的那样编译并运行该应用程序。如果您的应用程序一切正常，这将产生以下结果。

![JSF ajax 结果](img/05f7d5fe2fff902493d7da998702cd0a.png)

输入姓名并按显示消息按钮。您将看到以下结果，无需页面刷新/表单提交。

![JSF ajax 结果1](img/839057edf7eca4970e6f05d63001f7b1.png)