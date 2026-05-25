# Struts 2 和 Tiles 集成

* * *

在本章中，我们将详细介绍将 Tiles 框架与 Struts2 集成的步骤。Apache Tiles 是一个模板框架，旨在简化 Web 应用程序用户界面的开发。

首先，我们需要从[Apache Tiles](https://tiles.apache.org/)网站下载tiles jar 文件。您需要将以下 jar 文件添加到项目的类路径中。

*   瓷砖 api-xyzjar
*   瓷砖兼容 xyzjar
*   瓷砖核心 xyzjar
*   瓷砖-jsp-xyzjar
*   瓷砖-servlet-xyzjar

**除了上述内容之外，我们还必须从WEB-INF/lib**中的 struts2 下载中复制以下 jar 文件。

*   公共 beanutils-xyzjar
*   公共消化器 xyjar
*   struts2-tiles-插件-xyzjar

现在让我们为 Struts-Tiles 集成设置**web.xml**，如下所示。这里有两点需要注意。首先，我们需要告诉tiles，在哪里可以找到tiles配置文件**tiles.xml**。在我们的例子中，它将位于**/WEB-INF**文件夹下。接下来我们需要初始化Struts2下载附带的Tiles监听器。

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<web-app xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xmlns = "http://java.sun.com/xml/ns/javaee" 
   xmlns:web = "http://java.sun.com/xml/ns/javaee/web-app_2_5.xsd"
   xsi:schemaLocation = "http://java.sun.com/xml/ns/javaee 
   http://java.sun.com/xml/ns/javaee/web-app_2_5.xsd"
   id = "WebApp_ID" version = "2.5">
   <display-name>Struts2Example15</display-name>

   <context-param>
      <param-name>
         org.apache.tiles.impl.BasicTilesContainer.DEFINITIONS_CONFIG
      </param-name>

      <param-value>
         /WEB-INF/tiles.xml
      </param-value>
   </context-param>

   <listener>
      <listener-class>
         org.apache.struts2.tiles.StrutsTilesListener
      </listener-class>
   </listener>

   <filter>
      <filter-name>struts2</filter-name>
      <filter-class>
         org.apache.struts2.dispatcher.ng.filter.StrutsPrepareAndExecuteFilter
      </filter-class>
   </filter>

   <filter-mapping>
      <filter-name>struts2</filter-name>
      <url-pattern>/*</url-pattern>
   </filter-mapping>

   <welcome-file-list>
      <welcome-file>index.jsp</welcome-file>
   </welcome-file-list>
</web-app>

```

接下来让我们在 /WEB-INF 文件夹下创建**tiles.xml**，其中包含以下内容 -

```
<?xml version = "1.0" Encoding = "UTF-8" ?>

<!DOCTYPE tiles-definitions PUBLIC
   "-//Apache Software Foundation//DTD Tiles Configuration 2.0//EN"
   "http://tiles.apache.org/dtds/tiles-config_2_0.dtd">

<tiles-definitions>

   <definition name = "baseLayout" template="/baseLayout.jsp">
      <put-attribute name = "title"  value = "Template"/>
      <put-attribute name = "banner" value = "/banner.jsp"/>
      <put-attribute name = "menu"   value = "/menu.jsp"/>
      <put-attribute name = "body"   value = "/body.jsp"/>
      <put-attribute name = "footer"   value = "/footer.jsp"/>
   </definition>

   <definition name = "tiger" extends = "baseLayout">
      <put-attribute name = "title"  value = "Tiger"/>
      <put-attribute name = "body"   value = "/tiger.jsp"/>      
   </definition>

   <definition name = "lion" extends = "baseLayout">
      <put-attribute name = "title"  value = "Lion"/>
      <put-attribute name = "body"   value = "/lion.jsp"/>      
   </definition>

</tiles-definitions>

```

**接下来，我们在baseLayout.jsp**中定义基本的骨架布局。它有五个可重用/可重写区域。即**标题、横幅、菜单、正文**和**页脚**。我们为 baseLayout 提供默认值，然后创建两个从默认布局扩展的自定义项。Tiger 布局与基本布局类似，不同之处在于它使用 Tiger.jsp**作为**其正文并使用文本“Tiger”作为标题。同样，lion 布局与基本布局类似，只是它使用 lion.jsp**作为**其正文并使用文本“Lion”作为标题。

让我们看一下各个 jsp 文件。**以下是baseLayout.jsp**文件的内容-

```
<%@ taglib uri = "http://tiles.apache.org/tags-tiles" prefix = "tiles"%>
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"
   "http://www.w3.org/TR/html4/loose.dtd">

<html>
   <head>
      <meta http-equiv="Content-Type" content="text/html; charset = UTF-8">
      <title>
         <tiles:insertAttribute name = "title" ignore="true" />
      </title>
   </head>

   <body>
      <tiles:insertAttribute name = "banner" /><br/>
      <hr/>
      <tiles:insertAttribute name = "menu" /><br/>
      <hr/>
      <tiles:insertAttribute name = "body" /><br/>
      <hr/>
      <tiles:insertAttribute name = "footer" /><br/>
   </body>
</html>

```

在这里，我们只是组合了一个具有tiles属性的基本HTML页面。我们将图块属性插入到需要的位置。接下来，让我们创建一个包含以下内容的**banner.jsp文件 -**

```
<img src="http://www.tutorialspoint.com/images/tp-logo.gif"/>

```

menu.jsp文件将包含以下几行，它们是指向 TigerMenu.action 和 LionMenu.action struts 操作的链接**。**

```
<%@taglib uri = "/struts-tags" prefix = "s"%>

<a href = "<s:url action = "tigerMenu"/>" Tiger</a><br>
<a href = "<s:url action = "lionMenu"/>" Lion</a><br>

```

**lion.jsp**文件将包含以下内容 -

```
<img src="http://upload.wikimedia.org/wikipedia/commons/d/d2/Lion.jpg"/>
The lion

```

**Tiger.jsp**文件将包含以下内容 -

```
<img src="http://www.freewebs.com/tigerofdarts/tiger.jpg"/>
The tiger

```

接下来，让我们创建操作类文件**MenuAction.java**，其中包含以下内容 -

```
package com.tutorialspoint.struts2;

import com.opensymphony.xwork2.ActionSupport;

public class MenuAction extends ActionSupport {
   public String tiger() { return "tiger"; }
   public String lion() { return "lion"; }
}

```

这是一门非常简单的课程。我们声明了两个方法 Tiger() 和 lion() 分别返回 Tiger 和 Lion 作为结果。让我们将它们全部放在**struts.xml**文件中 -

```
<!DOCTYPE struts PUBLIC
"-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
"http://struts.apache.org/dtds/struts-2.0.dtd">

<struts>
   <package name = "default" extends = "struts-default">
      <result-types>
         <result-type name = "tiles" 
         class="org.apache.struts2.views.tiles.TilesResult" />
      </result-types>

      <action name = "*Menu" method = "{1}" 
         class = "com.tutorialspoint.struts2.MenuAction">
         <result name = "tiger" type = "tiles">tiger</result>
         <result name = "lion" type = "tiles">lion</result>
      </action>

   </package>
</struts>

```

让我们检查一下我们在上面的文件中做了什么。首先，我们声明了一个名为“tiles”的新结果类型，因为我们现在使用tiles而不是普通的jsp作为视图技术。Struts2 支持 Tiles View 结果类型，因此我们将结果类型“tiles”创建为“org.apache.struts2.view.tiles.TilesResult”类。

接下来，我们想说，如果请求是针对 /tigerMenu.action 的，则将用户带到老虎图块页面，如果请求是针对 /lionMenu.action 的，则将用户带到狮子图块页面。

我们使用一些正则表达式来实现这一点。在我们的操作定义中，我们说任何与模式“*Menu”匹配的内容都将由该操作处理。匹配的方法将在 MenuAction 类中调用。也就是说，tigerMenu.action 将调用 Tiger()，lionMenu.action 将调用 lion()。然后我们需要将结果映射到适当的图块页面。

现在右键单击项目名称，然后单击**“导出”>“WAR 文件”**以创建一个 War 文件。然后将此 WAR 部署到 Tomcat 的 webapps 目录中。最后，启动 Tomcat 服务器并尝试访问 URL **http://localhost:8080/HelloWorldStruts2/tigerMenu.jsp**。这将产生以下屏幕 -

![Struts 和 Tiles 集成](img/3012a7caee0d224d68b4966fb66e4c11.png)

同样，如果您转到 lionMenu.action 页面，您将看到使用相同图块布局的 lion 页面。