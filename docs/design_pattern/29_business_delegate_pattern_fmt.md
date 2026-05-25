# 设计模式-业务委托模式

业务委托模式用于解耦表示层和业务层。它基本上用于减少表示层代码中业务层代码的通信或远程查找功能。在业务层，我们有以下实体。

*   `客户端` - 表示层代码可以是 JSP、servlet 或 UI java 代码。
*   `业务委托` - 客户端实体提供对业务服务方法的访问的单个入口点类。
*   `LookUp Service` - 查找服务对象负责获取相关业务实现并提供对业务委托对象的业务对象访问。
*   `业务服务` - 业务服务接口。具体类实现该业务服务以提供实际的业务实现逻辑。

## 执行

我们将创建代表业务委托模式的各种实体的 `Client`、`BusinessDelegate`、`BusinessService`、`LookUpService`、`JMSService` 和 `EJBService`。

`BusinessDelegatePatternDemo`，我们的演示类，将使用 `BusinessDelegate` 和 `Client` 来演示业务委托模式的使用。

![业务委托模式 UML 图](img/c992d2a5a5c8329c25184c3f5c6d5d74.png)

## 步骤1

创建业务服务接口。

`业务服务.java`

```java
public interface BusinessService {
   public void doProcessing();
}
```

## 第2步

创建具体的服务类。

`EJBService.java`

```java
public class EJBService implements BusinessService {

   @Override
   public void doProcessing() {
      System.out.println("Processing task by invoking EJB Service");
   }
}
```

`JMSService.java`

```java
public class JMSService implements BusinessService {

   @Override
   public void doProcessing() {
      System.out.println("Processing task by invoking JMS Service");
   }
}
```

## 步骤3

创建企业查询服务。

`BusinessLookUp.java`

```java
public class BusinessLookUp {
   public BusinessService getBusinessService(String serviceType){

      if(serviceType.equalsIgnoreCase("EJB")){
         return new EJBService();
      }
      else {
         return new JMSService();
      }
   }
}
```

## 步骤4

创建业务代表。

`BusinessDelegate.java`

```java
public class BusinessDelegate {
   private BusinessLookUp lookupService = new BusinessLookUp();
   private BusinessService businessService;
   private String serviceType;

   public void setServiceType(String serviceType){
      this.serviceType = serviceType;
   }

   public void doTask(){
      businessService = lookupService.getBusinessService(serviceType);
      businessService.doProcessing();		
   }
}
```

## 步骤5

创建客户端。

`客户端.java`

```java
public class Client {

   BusinessDelegate businessService;

   public Client(BusinessDelegate businessService){
      this.businessService  = businessService;
   }

   public void doTask(){		
      businessService.doTask();
   }
}
```

## 步骤6

使用 `BusinessDelegate` 和 `Client` 类来演示业务委托模式。

`BusinessDelegatePatternDemo.java`

```java
public class BusinessDelegatePatternDemo {

   public static void main(String[] args) {

      BusinessDelegate businessDelegate = new BusinessDelegate();
      businessDelegate.setServiceType("EJB");

      Client client = new Client(businessDelegate);
      client.doTask();

      businessDelegate.setServiceType("JMS");
      client.doTask();
   }
}
```

## 步骤7

验证输出。

```
Processing task by invoking EJB Service
Processing task by invoking JMS Service
```