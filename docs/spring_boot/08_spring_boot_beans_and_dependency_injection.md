# Bean 和依赖注入

* * *

在 Spring Boot 中，我们可以使用 Spring Framework 来定义我们的 bean 及其依赖注入。@ComponentScan注解用于查找bean以及相应的用**@Autowired注解注入的****bean**。

 **如果您遵循 Spring Boot 典型布局，则无需为**@ComponentScan**注解指定任何参数。所有组件类文件都会自动注册到 Spring Beans 中。

以下示例提供了有关自动连接 Rest Template 对象并为其创建 Bean 的想法 -

```
@Bean
public RestTemplate getRestTemplate() {
   return new RestTemplate();
}

```

以下代码显示了主 Spring Boot 应用程序类文件中自动连接 Rest Template 对象和 Bean 创建对象的代码 -

```
package com.tutorialspoint.demo;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.web.client.RestTemplate;

@SpringBootApplication
public class DemoApplication {
@Autowired
   RestTemplate restTemplate;

   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
   @Bean
   public RestTemplate getRestTemplate() {
      return new RestTemplate();   
   }
}

```**