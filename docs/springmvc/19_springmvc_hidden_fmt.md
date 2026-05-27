# Spring MVC - 隐藏字段示例

以下示例描述了如何使用 Spring Web MVC 框架在表单中使用隐藏字段。首先，让我们准备好一个可用的 Eclipse IDE，并考虑以下步骤来使用 Spring Web 框架开发基于动态表单的 Web 应用程序。

| 步 | 描述 |
| 1 | 按照 `Spring MVC - Hello World` 章节中的说明，在 `com.tutorialspoint` 包下创建一个名为 `HelloWeb` 的项目。 |
| 2 | 在 `com.tutorialspoint` 包下创建 Java 类 `Student`、`StudentController`。 |
| 3 | 在 `jsp` 子文件夹下创建视图文件 `student.jsp`、`result.jsp`。 |
| 4 | 最后一步是创建源文件和配置文件的内容并导出应用程序，如下所述。 |

## Student.java

```java
package com.tutorialspoint;

public class Student {
   private Integer age;
   private String name;
   private Integer id;

   public void setAge(Integer age) {
      this.age = age;
   }
   public Integer getAge() {
      return age;
   }

   public void setName(String name) {
      this.name = name;
   }
   public String getName() {
      return name;
   }

   public void setId(Integer id) {
      this.id = id;
   }
   public Integer getId() {
      return id;
   }
}
```

## StudentController.java

```java
package com.tutorialspoint;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.servlet.ModelAndView;
import org.springframework.ui.ModelMap;

@Controller
public class StudentController {

   @RequestMapping(value = "/student", method = RequestMethod.GET)
   public ModelAndView student() {
      return new ModelAndView("student", "command", new Student());
   }

   @RequestMapping(value = "/addStudent", method = RequestMethod.POST)
   public String addStudent(@ModelAttribute("SpringWeb")Student student,
      ModelMap model) {
      model.addAttribute("name", student.getName());
      model.addAttribute("age", student.getAge());
      model.addAttribute("id", student.getId());

      return "result";
   }
}
```

在这里，对于第一个服务方法`Student()`，我们在 `ModelAndView` 对象中传递了一个名为“command”的空白 `Student` 对象，因为如果您使用 `<form:form`，Spring 框架需要一个名为“command”的`对象`> JSP 文件中的标签。因此，当调用`student()`方法时，它返回`student.jsp`视图。

第二个服务方法`addStudent()`将根据`HelloWeb/addStudent` URL上的 POST 方法调用。您将根据提交的信息准备模型对象。最后，服务方法将返回一个“结果”视图，这将导致渲染 `result.jsp`。

## student.jsp

```jsp
<%@taglib uri = "http://www.springframework.org/tags/form" prefix = "form"%>
<html>
   <head>
      <title>Spring MVC Form Handling</title>
   </head>
   <body>

      <h2>Student Information</h2>
      <form:form method = "POST" action = "/HelloWeb/addStudent">
         <table>
            <tr>
              <td><form:label path = "name">Name</form:label></td>
              <td><form:input path = "name" /></td>
            </tr>
            <tr>
              <td><form:label path = "age">Age</form:label></td>
              <td><form:input path = "age" /></td>
            </tr>
            <tr>
              <td>< </td>
              <td><form:hidden path = "id" value = "1" /></td>
            </tr>
            <tr>
              <td colspan = "2">
                  <input type = "submit" value = "Submit"/>
              </td>
            </tr>
         </table>
      </form:form>
   </body>
</html>
```

在这里，我们使用`<form:hidden />`标签来呈现 HTML 隐藏字段。

例如 -

```
<form:hidden path = "id" value = "1"/>
```

它将呈现以下 HTML 内容。

```
<input id = "id" name = "id" type = "hidden" value = "1"/>
```

## result.jsp

```jsp
<%@taglib uri = "http://www.springframework.org/tags/form" prefix = "form"%>
<html>
   <head>
      <title>Spring MVC Form Handling</title>
   </head>
   <body>

      <h2>Submitted Student Information</h2>
      <table>
         <tr>
            <td>Name</td>
            <td>${name}</td>
         </tr>
         <tr>
            <td>Age</td>
            <td>${age}</td>
         </tr>
         <tr>
            <td>ID</td>
            <td>${id}</td>
         </tr>
      </table>
   </body>
</html>
```

创建源文件和配置文件后，导出您的应用程序。右键单击您的应用程序并使用`Export → WAR File`选项并将`HelloWeb.war`文件保存在 Tomcat 的 `webapps` 文件夹中。

现在启动 Tomcat 服务器并确保您能够使用标准浏览器从 `webapps` 文件夹访问其他网页。尝试使用 URL – `http://localhost:8080/HelloWeb/student`，如果 Spring Web 应用程序一切正常，我们将看到以下屏幕。

![春天隐场](img/7b23b0b2fe224f6338a7411ffe67e838.png)

提交所需信息后，单击“提交”按钮以提交表格。如果您的 Spring Web 应用程序一切正常，我们将看到以下屏幕。

![春季隐藏字段结果](img/7ecb33015e7fa6a356ed3e3f80ff8a32.png)