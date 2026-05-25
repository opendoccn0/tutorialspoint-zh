# Spring MVC - 页面重定向示例

* * *

以下示例展示了如何编写一个简单的基于 Web 的应用程序，该应用程序利用重定向将 http 请求传输到另一个页面。首先，让我们准备一个可用的 Eclipse IDE，并考虑以下步骤来使用 Spring Web 框架开发基于动态表单的 Web 应用程序 -

| 步 | 描述 |
| 1 | 按照 Spring MVC - Hello World 章节中的说明，在 com.tutorialspoint 包下创建一个名为 HelloWeb 的项目。 |
| 2 | 在 com.tutorialspoint 包下创建一个 Java 类 WebController。 |
| 3 | 在jsp子文件夹下创建视图文件index.jsp、final.jsp。 |
| 4 | 最后一步是创建源文件和配置文件的内容并导出应用程序，如下所述。 |

## WebController.java

```
package com.tutorialspoint;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;

@Controller
public class WebController {

   @RequestMapping(value = "/index", method = RequestMethod.GET)
   public String index() {
	   return "index";
   }

   @RequestMapping(value = "/redirect", method = RequestMethod.GET)
   public String redirect() {

      return "redirect:finalPage";
   }

   @RequestMapping(value = "/finalPage", method = RequestMethod.GET)
   public String finalPage() {

      return "final";
   }
}

```

**以下是Spring视图文件index.jsp**的内容。这将是一个登陆页面，该页面将向 access-redirect 服务方法发送一个请求，该方法会将这个请求重定向到另一个服务方法，最后将显示一个Final.jsp 页面**。**

## 索引.jsp

```
<%@taglib uri = "http://www.springframework.org/tags/form" prefix = "form"%>
<html>
   <head>
      <title>Spring Page Redirection</title>
   </head>
   <body>
      <h2>Spring Page Redirection</h2>
      <p>Click below button to redirect the result to new page</p>
      <form:form method = "GET" action = "/HelloWeb/redirect">
         <table>
            <tr>
               <td>
                  <input type = "submit" value = "Redirect Page"/>
               </td>
            </tr>
         </table>  
      </form:form>
   </body>
</html>

```

## 最终.jsp

```
<%@taglib uri = "http://www.springframework.org/tags/form" prefix = "form"%>
<html>

   <head>
      <title>Spring Page Redirection</title>
   </head>

   <body>
      <h2>Redirected Page</h2>
   </body>

</html>

```

创建源文件和配置文件后，导出您的应用程序。右键单击您的应用程序，使用 Export → WAR File 选项并将 HelloWeb.war 文件保存在 Tomcat 的 webapps 文件夹中。

现在，启动 Tomcat 服务器并确保您能够使用标准浏览器从 webapps 文件夹访问其他网页。尝试使用 URL –http://localhost:8080/HelloWeb/index，如果 Spring Web 应用程序一切正常，您应该会看到以下屏幕。

![春季重定向表格](img/92053e062c9a98e521546192d373fbc4.png)

现在单击“重定向页面”按钮提交表单并进入最终的重定向页面。如果我们的 Spring Web 应用程序一切正常，我们应该看到以下屏幕 -

![Spring 重定向表单结果](img/b9cdcf9936d5c9f6822c81d6971c747d.png)