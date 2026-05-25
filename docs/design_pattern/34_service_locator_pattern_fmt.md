# 设计模式-服务定位器模式

当我们想要使用 JNDI 查找来定位各种服务时，就会使用服务定位器设计模式。考虑到查找服务的 JNDI 成本较高，服务定位器模式利用了缓存技术。第一次需要服务时，服务定位器在 JNDI 中查找并缓存服务对象。通过服务定位器进一步查找或相同服务是在其缓存中完成的，这在很大程度上提高了应用程序的性能。以下是此类设计模式的实体。

*   **服务** - 将处理请求的实际服务。此类服务的引用可在 JNDI 服务器中查看。
*   **上下文/初始上下文** - JNDI 上下文携带对用于查找目的的服务的引用。
*   **服务定位器** - 服务定位器是通过 JNDI 查找缓存服务来获取服务的单点联系。
*   **缓存** - 用于存储服务引用以重用它们的缓存。
*   **客户端** - 客户端是通过 `ServiceLocator` 调用服务的对象。

## 执行

我们将创建一个 `ServiceLocator`、`InitialContext`、`Cache`、`Service` 作为代表我们实体的各种对象。`Service1` 和 `Service2` 代表具体服务。

`ServiceLocatorPatternDemo` 是我们的演示类，在这里充当客户端，并将使用 `ServiceLocator` 来演示服务定位器设计模式。

![服务定位器模式 UML 图](img/8305b110f46f3366acdcb2ae42ef86da.png)

## 步骤1

创建服务接口。

`服务.java`

```java
public interface Service {
   public String getName();
   public void execute();
}
```

## 步骤2

创建具体服务。

`服务1.java`

```java
public class Service1 implements Service {
   public void execute(){
      System.out.println("Executing Service1");
   }

   @Override
   public String getName() {
      return "Service1";
   }
}
```

`服务2.java`

```java
public class Service2 implements Service {
   public void execute(){
      System.out.println("Executing Service2");
   }

   @Override
   public String getName() {
      return "Service2";
   }
}
```

## 步骤3

为 JNDI 查找创建 `InitialContext`。

`初始上下文.java`

```java
public class InitialContext {
   public Object lookup(String jndiName){

      if(jndiName.equalsIgnoreCase("SERVICE1")){
         System.out.println("Looking up and creating a new Service1 object");
         return new Service1();
      }
      else if (jndiName.equalsIgnoreCase("SERVICE2")){
         System.out.println("Looking up and creating a new Service2 object");
         return new Service2();
      }
      return null;		
   }
}
```

## 步骤4

创建缓存。

`缓存.java`

```java
import java.util.ArrayList;
import java.util.List;

public class Cache {

   private List<Service> services;

   public Cache(){
      services = new ArrayList<Service>();
   }

   public Service getService(String serviceName){

      for (Service service : services) {
         if(service.getName().equalsIgnoreCase(serviceName)){
            System.out.println("Returning cached  " + serviceName + " object");
            return service;
         }
      }
      return null;
   }

   public void addService(Service newService){
      boolean exists = false;

      for (Service service : services) {
         if(service.getName().equalsIgnoreCase(newService.getName())){
            exists = true;
         }
      }
      if(!exists){
         services.add(newService);
      }
   }
}
```

## 步骤5

创建服务定位器。

`服务定位器.java`

```java
public class ServiceLocator {
   private static Cache cache;

   static {
      cache = new Cache();		
   }

   public static Service getService(String jndiName){

      Service service = cache.getService(jndiName);

      if(service != null){
         return service;
      }

      InitialContext context = new InitialContext();
      Service service1 = (Service)context.lookup(jndiName);
      cache.addService(service1);
      return service1;
   }
}
```

## 步骤6

使用 `ServiceLocator` 演示服务定位器设计模式。

`ServiceLocatorPatternDemo.java`

```java
public class ServiceLocatorPatternDemo {
   public static void main(String[] args) {
      Service service = ServiceLocator.getService("Service1");
      service.execute();
      service = ServiceLocator.getService("Service2");
      service.execute();
      service = ServiceLocator.getService("Service1");
      service.execute();
      service = ServiceLocator.getService("Service2");
      service.execute();		
   }
}
```

## 步骤7

验证输出。

```
Looking up and creating a new Service1 object
Executing Service1
Looking up and creating a new Service2 object
Executing Service2
Returning cached  Service1 object
Executing Service1
Returning cached  Service2 object
Executing Service2
```