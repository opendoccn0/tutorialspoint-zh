# Struts 2 - 价值堆栈/OGNL

## 价值堆栈

值堆栈是一组多个对象，它们按提供的顺序保存以下对象：

| 顺序 | 对象和描述 |
|---|---|
| 1 | `临时对象`在页面执行期间会创建各种临时对象。例如，JSP 标记中循环的集合的当前迭代值。 |
| 2 | `模型对象`如果您在 Struts 应用程序中使用模型对象，则当前模型对象将放置在值堆栈上的操作之前。 |
| 3 | `动作对象`这将是当前正在执行的操作对象。 |
| 4 | `命名对象`这些对象包括 `#application`、`#session`、`#request`、`#attr` 和 `#parameters`，并引用相应的 Servlet 范围。 |

可以通过为 JSP、Velocity 或 Freemarker 提供的标签来访问值堆栈。我们将在单独的章节中研究各种标签，用于获取和设置 Struts 2.0 值堆栈。您可以在操作中获取 `valueStack` 对象，如下所示：

```
ActionContext.getContext().getValueStack()
```

一旦有了 `ValueStack` 对象，就可以使用以下方法来操作该对象：

| 顺序 | `ValueStack` 方法和说明 |
|---|---|
| 1 | `Object findValue(String expression)` 通过按默认搜索顺序针对堆栈评估给定表达式来查找值。 |
| 2 | `CompoundRoot getRoot()` 获取保存压入堆栈的对象的 `CompoundRoot`。 |
| 3 | `Object peek()` 获取栈顶的对象而不改变栈。 |
| 4 | `Object pop()` 获取栈顶的对象并将其从栈中移除。 |
| 5 | `void push(Object o)` 将这个对象放到栈顶。 |
| 6 | `void set(String key, Object o)` 使用给定的键在堆栈上设置一个对象，以便可以通过 `findValue(key,...)` 检索该对象。 |
| 7 | `void setDefaultType(Class defaultType)` 设置在获取值时未提供类型时要转换为的默认类型。 |
| 8 | `void setValue(String expression, Object value)` 尝试使用默认搜索顺序通过给定表达式设置堆栈中 bean 的属性。 |
| 9 | `Integer size()` 获取堆栈中对象的数量。 |

## OGNL（对象图导航语言）

对象图导航语言 (`OGNL`) 是一种功能强大的表达式语言，用于引用和操作 `ValueStack` 上的数据。`OGNL` 还有助于数据传输和类型转换。

`OGNL` 与 JSP 表达式语言非常相似。`OGNL` 基于在上下文中拥有根或默认对象的想法。可以使用标记符号（井号 `#`）来引用默认对象或根对象的属性。

如前所述，`OGNL` 基于上下文，Struts 构建了一个 `ActionContext` 映射以与 `OGNL` 一起使用。`ActionContext` 映射由以下部分组成：

* `application` - 应用程序范围的变量
* `session` - 会话范围变量
* `root/valueStack` - 所有操作变量都存储在这里
* `request` - 请求作用域变量
* `parameters` - 请求参数
* `attr` - 存储在页面、请求、会话和应用程序范围中的属性

重要的是要理解 `Action` 对象在值堆栈中始终可用。因此，如果您的 `Action` 对象具有属性 `x` 和 `y`，您就可以随时使用。

`ActionContext` 中的对象使用井号 `#` 引用，但是，可以直接引用值堆栈中的对象。

例如，如果 `employee` 是操作类的属性，则可以按如下方式引用它：

```
<s:property value = "name"/>
```

而不是：

```
<s:property value = "#name"/>
```

如果会话中有一个名为 `login` 的属性，您可以按如下方式检索它：

```
<s:property value = "#session.login"/>
```

`OGNL` 还支持处理集合 - 即 `Map`、`List` 和 `Set`。例如，要显示颜色的下拉列表，您可以这样做：

```
<s:select name = "color" list = "{'red','yellow','green'}" />
```

`OGNL` 表达式巧妙地将 `'red'`、`'yellow'`、`'green'` 解释为颜色并基于此构建列表。

当我们研究不同的标签时，`OGNL` 表达式将在接下来的章节中广泛使用。因此，我们不要孤立地看待它们，而是使用表单标签/控制标签/数据标签和 Ajax 标签部分中的一些示例来了解它们。

## ValueStack/OGNL 示例

### 创建动作

让我们考虑下面的操作类，我们在其中访问 `valueStack`，然后设置一些我们将在视图（即 JSP 页面）中使用 `OGNL` 访问的键。

```
package com.tutorialspoint.struts2;

import java.util.*; 

import com.opensymphony.xwork2.util.ValueStack;
import com.opensymphony.xwork2.ActionContext;
import com.opensymphony.xwork2.ActionSupport;

public class HelloWorldAction extends ActionSupport {
   private String name;

   public String execute() throws Exception {
      ValueStack stack = ActionContext.getContext().getValueStack();
      Map<String, Object> context = new HashMap<String, Object>();

      context.put("key1", new String("This is key1")); 
      context.put("key2", new String("This is key2"));
      stack.push(context);

      System.out.println("Size of the valueStack: " + stack.size());
      return "success";
   }  

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }
}
```

实际上，Struts 2 在执行时会将您的操作添加到 `valueStack` 的顶部。因此，将内容放入值堆栈的常用方法是将值的 getter/setter 添加到 `Action` 类中，然后使用 `<s:property>` 标记来访问值。但我正在向您展示 `ActionContext` 和 `ValueStack` 在 Struts 中到底是如何工作的。

### 创建视图

让我们在 Eclipse 项目的 `WebContent` 文件夹中创建以下 JSP 文件 `HelloWorld.jsp`。如果操作返回成功，将显示此视图：

```
<%@ page contentType = "text/html; charset = UTF-8" %>
<%@ taglib prefix = "s" uri = "/struts-tags" %>

<html>
   <head>
      <title>Hello World</title>
   </head>

   <body>
      Entered value : <s:property value = "name"/><br/>
      Value of key 1 : <s:property value = "key1" /><br/>
      Value of key 2 : <s:property value = "key2" /> <br/>
   </body>
</html>
```

我们还需要在 `WebContent` 文件夹中创建 `index.jsp`，其内容如下：

```
<%@ page language = "java" contentType = "text/html; charset = ISO-8859-1"
   pageEncoding = "ISO-8859-1"%>
<%@ taglib prefix = "s" uri = "/struts-tags"%>
   <!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" 
   "http://www.w3.org/TR/html4/loose.dtd">

<html>
   <head>
      <title>Hello World</title>
   </head>

   <body>
      <h1>Hello World From Struts2</h1>
      <form action = "hello">
         <label for = "name">Please enter your name</label><br/>
         <input type = "text" name = "name"/>
         <input type = "submit" value = "Say Hello"/>
      </form>
   </body>
</html>
```

### 配置文件

`struts.xml` 文件内容：

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<!DOCTYPE struts PUBLIC
   "-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
   "http://struts.apache.org/dtds/struts-2.0.dtd">

<struts>
   <constant name = "struts.devMode" value = "true" />
   <package name = "helloworld" extends = "struts-default">

      <action name = "hello" 
         class = "com.tutorialspoint.struts2.HelloWorldAction" 
         method = "execute">
         <result name = "success">/HelloWorld.jsp</result>
      </action>

   </package>
</struts>
```

`web.xml` 文件内容：

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<web-app xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xmlns = "http://java.sun.com/xml/ns/javaee" 
   xmlns:web = "http://java.sun.com/xml/ns/javaee/web-app_2_5.xsd"
   xsi:schemaLocation = "http://java.sun.com/xml/ns/javaee 
   http://java.sun.com/xml/ns/javaee/web-app_3_0.xsd"
   id = "WebApp_ID" version = "3.0">

   <display-name>Struts 2</display-name>

   <welcome-file-list>
      <welcome-file>index.jsp</welcome-file>
   </welcome-file-list>

   <filter>
      <filter-name>struts2</filter-name>
      <filter-class>
         org.apache.struts2.dispatcher.FilterDispatcher
      </filter-class>
   </filter>

   <filter-mapping>
      <filter-name>struts2</filter-name>
      <url-pattern>/*</url-pattern>
   </filter-mapping>
</web-app>
```

右键单击项目名称，然后单击“导出”>“WAR 文件”以创建 War 文件。然后将此 WAR 部署到 Tomcat 的 `webapps` 目录中。

最后，启动 Tomcat 服务器并尝试访问 URL `http://localhost:8080/HelloWorldStruts2/index.jsp`。这将产生以下屏幕：

![你好世界Struts 4](img/53f50e6ed44a5349aaa128c50effacf7.png)

现在在给定的文本框中输入任何单词，然后单击 “Say Hello” 按钮来执行定义的操作。现在，如果您检查生成的日志，您将在底部找到以下文本：

```
Size of the valueStack: 3
```

这将显示以下屏幕，其中将显示您将输入的任何值以及我们放在 `ValueStack` 上的 `key1` 和 `key2` 的值。