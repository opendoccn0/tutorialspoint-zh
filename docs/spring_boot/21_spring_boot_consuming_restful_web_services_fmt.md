# 使用 RESTful Web 服务

本章将详细讨论如何使用 jQuery AJAX 使用 RESTful Web 服务。

创建一个简单的 Spring Boot Web 应用程序并编写一个控制器类文件，用于重定向到 HTML 文件以使用 RESTful Web 服务。

我们需要在构建配置文件中添加 Spring Boot 启动器 Thymeleaf 和 Web 依赖项。

对于 Maven 用户，请在 `pom.xml` 文件中添加以下依赖项。

```xml
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-thymeleaf</artifactId>
</dependency>

<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

对于 Gradle 用户，请将以下依赖项添加到您的 `build.gradle` 文件中：

```groovy
compile group: ‘org.springframework.boot’, name: ‘spring-boot-starter-thymeleaf’
compile(‘org.springframework.boot:spring-boot-starter-web’)
```

## 创建控制器

`@Controller` 类文件的代码如下：

```java
@Controller
public class ViewController {
}
```

您可以定义请求 URI 方法来重定向到 HTML 文件，如下所示：

```java
@RequestMapping("/view-products")
public String viewProducts() {
   return "view-products";
}
@RequestMapping("/add-products")
public String addProducts() {
   return "add-products";
}
```

此 API `http://localhost:9090/products` 应返回以下 JSON 作为响应：

```json
[
   {
      "id": "1",
      "name": "Honey"
   },
   {
      "id": "2",
      "name": "Almond"
   }
]
```

现在，在类路径中的 `templates` 目录下创建一个 `view-products.html` 文件。

在 HTML 文件中，我们添加了 jQuery 库并编写了在页面加载时使用 RESTful Web 服务的代码。

```html
<script src = "https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js"></script>
<script>
$(document).ready(function(){
   $.getJSON("http://localhost:9090/products", function(result){
      $.each(result, function(key,value) {
         $("#productsJson").append(value.id+" "+value.name+" ");
      }); 
   });
});
</script>
```

## 使用 POST 方法

`POST` 方法和此 URL `http://localhost:9090/products` 应包含以下请求正文和响应正文。

请求正文的代码如下：

```json
{
   "id":"3",
   "name":"Ginger"
}
```

响应主体的代码如下：

```
Product is created successfully
```

现在，在类路径中的 `templates` 目录下创建 `add-products.html` 文件。

在 HTML 文件中，我们添加了 jQuery 库并编写了在单击按钮时将表单提交到 RESTful Web 服务的代码。

```html
<script src = "https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js"></script>
<script>
   $(document).ready(function() {
      $("button").click(function() {
         var productmodel = {
            id : "3",
            name : "Ginger"
         };
         var requestJSON = JSON.stringify(productmodel);
         $.ajax({
            type : "POST",
            url : "http://localhost:9090/products",
            headers : {
               "Content-Type" : "application/json"
            },
            data : requestJSON,
            success : function(data) {
               alert(data);
            },
            error : function(data) {
            }
         });
      });
   });
</script>
```

## 完整的代码

### Maven – `pom.xml` 文件

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

<modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>demo</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>
   <name>demo</name>
   <description>Demo project for Spring Boot</description>

<parent>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-parent</artifactId>
      <version>1.5.8.RELEASE</version>
      <relativePath />
   </parent>

<properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
      <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
      <java.version>1.8</java.version>
   </properties>

<dependencies>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-web</artifactId>
      </dependency>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
</dependencies>
</project>
```

# Spring Boot 应用程序示例

## 项目配置

首先，我们为项目添加必要的依赖和构建配置。

### Maven 配置

在 `pom.xml` 文件中，添加以下依赖和构建插件：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-thymeleaf</artifactId>
</dependency>
</dependencies>

<build>
    <plugins>
        <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
        </plugin>
    </plugins>
</build>
```

### Gradle 配置

Gradle 的配置文件 `build.gradle` 如下：

```groovy
buildscript {
    ext {
        springBootVersion = ‘1.5.8.RELEASE’
    }
    repositories {
        mavenCentral()
    }
    dependencies {
        classpath("org.springframework.boot:spring-boot-gradle-plugin:${springBootVersion}")
    }
}

apply plugin: ‘java’
apply plugin: ‘eclipse’
apply plugin: ‘org.springframework.boot’

group = ‘com.tutorialspoint’
version = ‘0.0.1-SNAPSHOT’
sourceCompatibility = 1.8

repositories {
    mavenCentral()
}

dependencies {
    compile(‘org.springframework.boot:spring-boot-starter-web’)
    compile group: ‘org.springframework.boot’, name: ‘spring-boot-starter-thymeleaf’
    testCompile(‘org.springframework.boot:spring-boot-starter-test’)
}
```

## 源代码文件

### 控制器类

控制器类文件 `ViewController.java` 如下：

```java
package com.tutorialspoint.demo.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
public class ViewController {
    @RequestMapping(“/view-products”)
    public String viewProducts() {
        return “view-products”;
    }
    @RequestMapping(“/add-products”)
    public String addProducts() {
        return “add-products”;
    }
}
```

### HTML 模板

`view-products.html` 文件如下：

```html
<!DOCTYPE html>
<html>
    <head>
        <meta charset = "ISO-8859-1"/>
        <title>View Products</title>
        <script src = "https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js"></script>

<script>
            $(document).ready(function(){
                $.getJSON("http://localhost:9090/products", function(result){
                    $.each(result, function(key,value) {
                        $("#productsJson").append(value.id+" "+value.name+" ");
                    });
                });
            });
        </script>
    </head>

<body>
        <div id = "productsJson"> </div>
    </body>
</html>
```

`add-products.html` 文件如下：

```html
<!DOCTYPE html>
<html>
    <head>
        <meta charset = "ISO-8859-1" />
        <title>Add Products</title>
        <script src = "https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js"></script>

<script>
            $(document).ready(function() {
                $("button").click(function() {
                    var productmodel = {
                        id : "3",
                        name : "Ginger"
                    };
                    var requestJSON = JSON.stringify(productmodel);
                    $.ajax({
                        type : "POST",
                        url : "http://localhost:9090/products",
                        headers : {
                            "Content-Type" : "application/json"
                        },
                        data : requestJSON,
                        success : function(data) {
                            alert(data);
                        },
                        error : function(data) {
                        }
                    });
                });
            });
        </script>
    </head>

<body>
        <button>Click here to submit the form</button>
    </body>
</html>
```

### 主应用程序类

主要的 Spring Boot 应用程序类文件如下：

```java
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {
    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }
}
```

## 构建与运行

现在，您可以创建可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring Boot 应用程序。

### 使用 Maven 构建

对于 Maven，请使用如下命令：

```bash
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到 JAR 文件。

### 使用 Gradle 构建

对于 Gradle，使用如下命令：

```bash
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在 `build/libs` 目录下找到 JAR 文件。

### 运行应用程序

使用以下命令运行 JAR 文件：

```bash
java –jar <JARFILE>
```

现在，应用程序已在 Tomcat 端口 `8080` 上启动。

![在 Tomcat Port_8080 上启动应用程序](img/2bfc896ab2d38d1f586930ff82ea97b3.png)

现在在网络浏览器中点击 URL，您可以看到如图所示的输出 -

`http://localhost:8080/view-products`

![1蜂蜜_2杏仁](img/365430471726727361997480e94d4d98.png)

`http://localhost:8080/add-products`

![提交表单 Spring Boot](img/60d80ef7601c7faa461d64e18e06d985.png)

现在，单击按钮“单击此处提交表单”，您可以看到如图所示的结果 -

![提交表单 Spring Boot 输出窗口](img/2ee31f227a002c38de76fbcd7b6201d6.png)

现在，点击查看产品 URL 并查看创建的产品。

`http://localhost:8080/view-products`

![1蜂蜜 2杏仁 3生姜](img/9c58f6eacc6a080499c718be19a952af.png)

## 使用 AngularJS

要使用 Angular JS 使用 API，您可以使用下面给出的示例 -

使用以下代码创建 Angular JS 控制器以使用 GET API - `http://localhost:9090/products` -：

```javascript
angular.module('demo', [])
.controller('Hello', function($scope, $http) {
    $http.get('http://localhost:9090/products').
    then(function(response) {
        $scope.products = response.data;
    });
});
```

使用以下代码创建 Angular JS 控制器以使用 POST API - `http://localhost:9090/products` -：

```javascript
angular.module('demo', [])
.controller('Hello', function($scope, $http) {
    $http.post('http://localhost:9090/products',data).
    then(function(response) {
        console.log("Product created successfully");
    });
});
```

**注意**- `Post` 方法数据表示 JSON 格式的请求正文以创建产品。