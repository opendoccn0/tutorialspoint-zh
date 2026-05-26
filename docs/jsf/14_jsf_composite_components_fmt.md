# JSF - 复合组件

JSF 为开发人员提供了定义自己的自定义组件的强大功能，这些组件可用于呈现自定义内容。

## 定义自定义组件

在 JSF 中定义自定义组件是一个两步过程。

| 步 | 描述 |
| --- | --- |
| 1a | 创建一个资源文件夹。在资源文件夹中创建一个具有复合命名空间的 xhtml 文件。 |
| 1b | 使用复合标签`composite:interface`、`composite:attribute`和`composite:implementation`来定义复合组件的内容。在`composite:implementation`中使用`cc.attrs`来获取使用`composite:interface`中的`composite:attribute`定义的变量。 |

### 步骤 1a：创建自定义组件：`loginComponent.xhtml`

在`resources`文件夹中创建一个文件夹`tutorialspoint`，并在其中创建一个文件`loginComponent.xhtml`。

在 html header 中使用复合命名空间。

```xml
<html xmlns = "http://www.w3.org/1999/xhtml"   
   xmlns:h = "http://java.sun.com/jsf/html"
   xmlns:f = "http://java.sun.com/jsf/core"
   xmlns:composite = "http://java.sun.com/jsf/composite">
...
</html>
```

### 步骤 1b：使用复合标签：`loginComponent.xhtml`

下表描述了复合标签的使用。

| 序列号 | 标签和描述 |
| --- | --- |
| 1 | `composite:interface`声明要在`composite:implementation`中使用的可配置值。 |
| 2 | `composite:attribute`配置值使用此标签声明。 |
| 3 | `composite:implementation`声明 JSF 组件。可以使用`#{cc.attrs.attribute-name}`表达式访问`composite:interface`中定义的可配置值。 |

```xml
<composite:interface>
   <composite:attribute name = "usernameLabel" />
   <composite:attribute name = "usernameValue" />
</composite:interface>

<composite:implementation>
<h:form>
   #{cc.attrs.usernameLabel} : 
   <h:inputText id = "username" value = "#{cc.attrs.usernameValue}" />
</h:form>
</composite:implementation>
```

## 使用自定义组件

在 JSF 中使用自定义组件是一个简单的过程。

| 步 | 描述 |
| --- | --- |
| 2a | 创建一个 xhtml 文件并使用自定义组件的命名空间。命名空间将为`http://java.sun.com/jsf/<folder-name>`，其中`folder-name`是包含自定义组件的资源目录中的文件夹。 |
| 2b | 将自定义组件用作普通 JSF 标记。 |

### 步骤 2a：使用自定义命名空间：`home.xhtml`

```xml
<html xmlns = "http://www.w3.org/1999/xhtml"   
   xmlns:h = "http://java.sun.com/jsf/html"
   xmlns:ui = "http://java.sun.com/jsf/facelets"
   xmlns:tp = "http://java.sun.com/jsf/composite/tutorialspoint">
```

### 步骤 2b：使用自定义标签：`home.xhtml` 并传递值

```xml
<h:form>
   <tp:loginComponent 
      usernameLabel = "Enter User Name: " 
      usernameValue = "#{userData.name}" />
</h:form>
```

## 应用示例

让我们创建一个测试 JSF 应用程序来测试 JSF 中的自定义组件。

| 步 | 描述 |
| --- | --- |
| 1 | 按照*JSF - 第一个应用程序*章节中的说明，在`com.tutorialspoint.test`包下创建一个名为`helloworld`的项目。 |
| 2 | 在`src → main`文件夹下创建`resources`文件夹。 |
| 3 | 在`src→main→resources`文件夹下创建`tutorialspoint`文件夹。 |
| 4 | 在`src→main→resources→tutorialspoint`文件夹下创建`loginComponent.xhtml`文件。 |
| 5 | 如下所述修改`UserData.java`文件。 |
| 6 | 按如下所述修改`home.xhtml`。其余文件保持不变。 |
| 7 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |
| 8 | 最后，以 war 文件的形式构建应用程序并将其部署在 Apache Tomcat Web 服务器中。 |
| 9 | 使用适当的 URL 启动您的 Web 应用程序，如下面最后一步中所述。 |

### `loginComponent.xhtml`

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns = "http://www.w3.org/1999/xhtml"   
   xmlns:h = "http://java.sun.com/jsf/html"
   xmlns:f = "http://java.sun.com/jsf/core"
   xmlns:composite = "http://java.sun.com/jsf/composite">

   <composite:interface>
      <composite:attribute name = "usernameLabel" />
      <composite:attribute name = "usernameValue" />
      <composite:attribute name = "passwordLabel" />
      <composite:attribute name = "passwordValue" />
      <composite:attribute name = "loginButtonLabel" />
      <composite:attribute name = "loginButtonAction" 
         method-signature = "java.lang.String login()" />
   </composite:interface>

   <composite:implementation>
      <h:form>
         <h:message for = "loginPanel" style = "color:red;" />

         <h:panelGrid columns = "2" id = "loginPanel">
            #{cc.attrs.usernameLabel} : 
            <h:inputText id = "username" value = "#{cc.attrs.usernameValue}" />
            #{cc.attrs.passwordLabel} : 
            <h:inputSecret id = "password" value = "#{cc.attrs.passwordValue}" />
         </h:panelGrid>

         <h:commandButton action = "#{cc.attrs.loginButtonAction}" 
            value = "#{cc.attrs.loginButtonLabel}"/>
      </h:form>
   </composite:implementation>
</html>
```

### `UserData.java`

```java
package com.tutorialspoint.test;

import java.io.Serializable;

import javax.faces.bean.ManagedBean;
import javax.faces.bean.SessionScoped;

@ManagedBean(name = "userData", eager = true)
@SessionScoped
public class UserData implements Serializable {
   private static final long serialVersionUID = 1L;
   private String name;
   private String password;

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }

   public String getPassword() {
      return password;
   }

   public void setPassword(String password) {
      this.password = password;
   }	

   public String login() {
      return "result";
   }	
}
```

### `home.xhtml`

```xml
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
      <h2>Custom Component Example</h2>

      <h:form>
      <tp:loginComponent 
         usernameLabel = "Enter User Name: " 
         usernameValue = "#{userData.name}" 
         passwordLabel = "Enter Password: " 
         passwordValue = "#{userData.password}"
         loginButtonLabel = "Login" 
         loginButtonAction = "#{userData.login}" />
      </h:form>
   </h:body>
</html>
```

准备好完成所有更改后，让我们像在*JSF - 第一个应用程序*章节中所做的那样编译并运行该应用程序。如果您的应用程序一切正常，这将产生以下结果。

![JSF 自定义组件](img/476357e1ad3ad4ea47cea61e69528877.png)