# JSF - 表达式语言

JSF 提供了丰富的表达语言。我们可以使用`#{操作表达式}`表示法编写普通操作。以下是 JSF 表达式语言的一些优点。

*   可以引用 bean 属性，其中 bean 可以是存储在请求、会话或应用程序范围中的对象，也可以是托管 bean。
*   提供对集合元素的轻松访问，集合可以是列表、映射或数组。
*   提供对预定义对象（例如请求）的轻松访问。
*   算术、逻辑和关系运算可以使用表达式语言来完成。
*   自动类型转换。
*   将缺失值显示为空字符串而不是 `NullPointerException`。

## 应用示例

让我们创建一个测试 JSF 应用程序来测试表达式语言。

| 步 | 描述 |
| --- | --- |
| 1 | 按照`JSF - 第一个应用程序章节`中的说明，在`com.tutorialspoint.test`包下创建一个名为`helloworld`的项目。 |
| 2 | 修改`com.tutorialspoint.test`包下的`UserData.java`，如下所述。 |
| 3 | 按如下所述修改`home.xhtml`。其余文件保持不变。 |
| 4 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |
| 5 | 最后，以 war 文件的形式构建应用程序并将其部署在 Apache Tomcat Web 服务器中。 |
| 6 | 使用适当的 URL 启动您的 Web 应用程序，如下面最后一步中所述。 |

### UserData.java

```java
package com.tutorialspoint.test;

import java.io.Serializable;
import java.util.Date;

import javax.faces.bean.ManagedBean;
import javax.faces.bean.SessionScoped;

@ManagedBean(name = "userData", eager = true)
@SessionScoped
public class UserData implements Serializable {
   private static final long serialVersionUID = 1L;
   private Date createTime = new Date();
   private String message = "Hello World!";

   public Date getCreateTime() {
      return(createTime);
   }

   public String getMessage() {
      return(message);
   }
}
```

### home.xhtml

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns = "http://www.w3.org/1999/xhtml"
   xmlns:f = "http://java.sun.com/jsf/core"    
   xmlns:h = "http://java.sun.com/jsf/html">

   <h:head>
      <title>JSF Tutorial!</title>
   </h:head>

   <h:body>
      <h2>Expression Language Example</h2>
      Creation time: 
      <h:outputText value = "#{userData.createTime}"/>
      <br/><br/>
      Message: 
      <h:outputText value = "#{userData.message}"/>
   </h:body>
</html>
```

准备好完成所有更改后，让我们像在`JSF - 第一个应用程序章节`中所做的那样编译并运行该应用程序。如果您的应用程序一切正常，这将产生以下结果。

![JSF 表达式语言结果](img/b10face8d519d384a6acd68ced751113.png)