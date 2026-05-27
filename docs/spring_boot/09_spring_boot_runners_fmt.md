# Spring Boot - 跑步者

Application Runner 和 Command Line Runner 接口允许您在 Spring Boot 应用程序启动后执行代码。您可以在应用程序启动后立即使用这些接口执行任何操作。本章详细讨论它们。

## 应用程序运行者

`Application Runner` 是 Spring Boot 应用程序启动后用于执行代码的接口。下面给出的示例显示了如何在主类文件上实现 `Application Runner` 接口。

```java
package com.tutorialspoint.demo;

import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication implements ApplicationRunner {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
   @Override
   public void run(ApplicationArguments arg0) throws Exception {
      System.out.println("Hello World from Application Runner");
   }
}
```

现在，如果您从 `Application Runner` 观察 Hello World 下面的控制台窗口，就会发现 `println` 语句是在 Tomcat 启动后执行的。下面的截图是否相关？

![来自应用程序运行程序的 Hello World](img/d7d664029af9d25cf011dc40352abe0b.png)

## 命令行运行器

`Command Line Runner` 是一个界面。它用于在 Spring Boot 应用程序启动后执行代码。下面给出的示例显示了如何在主类文件上实现 `Command Line Runner` 接口。

```java
package com.tutorialspoint.demo;

import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication implements CommandLineRunner {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
   @Override
   public void run(String... arg0) throws Exception {
      System.out.println("Hello world from Command Line Runner");
   }
}
```

查看下面的控制台窗口“Hello world from Command Line Runner” `println` 语句是在 Tomcat 启动后执行的。

![命令行运行器](img/af814f2715f54f19f202af570b26cdfa.png)