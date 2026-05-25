# Spring Boot 和 H2 - REST API

* * *

与上一章[应用程序设置](/spring_boot_h2/spring_boot_h2_project_setup.htm)一样，我们已经在 Spring Boot 项目中创建了所需的文件。现在在 POSTMAN 中创建以下集合来测试 REST API。

![邮递员结构](img/93a3e39f277fea26ea6193f4b0e6ace2.png)

*   **GET 获取所有员工**- 返回所有员工的 GET 请求。

*   **POST 添加员工**- 创建员工的 POST 请求。

*   **PUT 更新员工**- 更新现有员工的 PUT 请求。

*   **GET An Employee** - 获取通过其 ID 标识的员工的 GET 请求。

*   **删除员工**- 删除由其 id 标识的员工的删除请求。

## 获取所有员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employees**

## 添加员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

## 更新员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **PUT**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie.roberts@gmail.com"  
}   

```

## 获取员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employee/1** - 其中 1 是员工 ID

## 删除员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 -**删除**

*   URL - **http://localhost:8080/emp/employee/1** - 其中 1 是员工 ID