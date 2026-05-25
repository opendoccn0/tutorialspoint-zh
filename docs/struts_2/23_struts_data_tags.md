# Struts 2 - 数据标签

* * *

Struts 2**数据标签**主要用于操作页面上显示的数据。下面列出了重要的数据标签：<从这里开始>

## 动作标签

该标记使开发人员能够通过指定操作名称和可选的命名空间直接从 JSP 页面调用操作。标签的主体内容用于呈现操作的结果。除非指定了executeResult 参数，否则在struts.xml 中为此操作定义的任何结果处理器都将被忽略。

```
<div>Tag to execute the action</div>
<br />
<s:action name = "actionTagAction" executeresult = "true" />
<br />
<div>To invokes special method  in action class</div>
<br />
<s:action name = "actionTagAction!specialMethod" executeresult = "true" />

```

[检查详细示例](/struts_2/struts_action_tag.htm)

## 包含标签

这些**include**将用于在另一个 JSP 页面中包含 JSP 文件。

```
<-- First Syntax -->
<s:include value = "myJsp.jsp" />

<-- Second Syntax -->
<s:include value = "myJsp.jsp">
   <s:param name = "param1" value = "value2" />
   <s:param name = "param2" value = "value2" />
</s:include>

<-- Third Syntax -->
<s:include value = "myJsp.jsp">
   <s:param name = "param1">value1</s:param>
   <s:param name = "param2">value2</s:param>
</s:include>

```

[检查详细示例](/struts_2/struts_include_tag.htm)

## 豆标签

这些**bean**标记实例化符合 JavaBeans 规范的类。该标签有一个主体，其中可以包含许多 Param 元素来设置该类上的任何修改器方法。如果在 BeanTag 上设置了 var 属性，它会将实例化的 bean 放入堆栈的上下文中。

```
<s:bean name = "org.apache.struts2.util.Counter" var = "counter">
   <s:param name = "first" value = "20"/>
   <s:param name = "last" value = "25" />
</s:bean>

```

[检查详细示例](/struts_2/struts_bean_tag.htm)

## 日期标签

这些**日期**标签将允许您以快速、简单的方式格式化日期。您可以指定自定义格式（例如“dd/MM/yyyy hh:mm”），可以生成易于阅读的符号（例如“2 小时 14 分钟内”），或者您可以使用预定义的格式在属性文件中键入“struts.date.format”。

```
<s:date name = "person.birthday" format = "dd/MM/yyyy" />
<s:date name = "person.birthday" format = "%{getText('some.i18n.key')}" />
<s:date name = "person.birthday" nice="true" />
<s:date name = "person.birthday" />

```

[检查详细示例](/struts_2/struts_date_tag.htm)

## 参数标签

这些**param**标签可用于参数化其他标签。该标签有以下两个参数。

*   name (String) - 参数的名称

*   value (Object) − 参数的值

```
<pre>
   <ui:component>
      <ui:param name = "key"     value = "[0]"/>
      <ui:param name = "value"   value = "[1]"/>
      <ui:param name = "context" value = "[2]"/>
   </ui:component>
</pre>

```

[检查详细示例](/struts_2/struts_param_tag.htm)

## 财产标签

这些**属性**标记用于获取值的属性，如果未指定，则默认位于堆栈顶部。

```
<s:push value = "myBean">
   <!-- Example 1: -->
   <s:property value = "myBeanProperty" />

   <!-- Example 2: -->TextUtils
   <s:property value = "myBeanProperty" default = "a default value" />
</s:push>

```

[检查详细示例](/struts_2/struts_property_tag.htm)

## 推送标签

这些**推送**标签用于将值推送到堆栈上以简化使用。

```
<s:push value = "user">
   <s:propery value = "firstName" />
   <s:propery value = "lastName" />
</s:push>

```

[检查详细示例](/struts_2/struts_push_tag.htm)

## 设置标签

这些**设置**标签将值分配给指定范围内的变量。当您希望将变量分配给复杂表达式，然后每次简单地引用该变量而不是复杂表达式时，它非常有用。可用的范围有**application 、 session 、 request 、 page**和**action**。

```
<s:set name = "myenv" value = "environment.name"/>
<s:property value = "myenv"/>

```

[检查详细示例](/struts_2/struts_set_tag.htm)

## 文本标签

这些**文本**标记用于呈现 I18n 文本消息。

```
<!-- First Example -->
<s:i18n name = "struts.action.test.i18n.Shop">
   <s:text name = "main.title"/>
</s:i18n>

<!-- Second Example -->
<s:text name = "main.title" />

<!-- Third Examlpe -->
<s:text name = "i18n.label.greetings">
   <s:param >Mr Smith</s:param>
</s:text>

```

[检查详细示例](/struts_2/struts_text_tag.htm)

## 网址标签

这些**url**标签用于创建 URL。

```
<-- Example 1 -->
<s:url value = "editGadget.action">
   <s:param name = "id" value = "%{selected}" />
</s:url>

<-- Example 2 -->
<s:url action = "editGadget">
   <s:param name = "id" value = "%{selected}" />
</s:url>

<-- Example 3-->
<s:url includeParams="get">
   <s:param name = "id" value = "%{'22'}" />
</s:url>

```

[检查详细示例](/struts_2/struts_url_tag.htm)