# 设计模式-拦截过滤器模式

当我们想要对应用程序的请求或响应进行一些预处理/后处理时，可以使用拦截过滤器设计模式。在将请求传递到实际目标应用程序之前，定义过滤器并将其应用于请求。过滤器可以对请求进行身份验证/授权/日志记录或跟踪，然后将请求传递给相应的处理程序。以下是此类设计模式的实体。

*   `Filter` - 过滤器将在请求处理程序执行请求之前或之后执行某些任务。
*   `过滤器链` - 过滤器链携带多个过滤器并帮助在目标上按定义的顺序执行它们。
*   `Target` - 目标对象是请求处理程序。
*   `过滤器管理器` - 过滤器管理器管理过滤器和过滤器链。
*   `客户端` - 客户端是向目标对象发送请求的对象。

## 执行

我们将创建 `FilterChain`、`FilterManager`、`Target`、`Client` 作为代表我们实体的各种对象。`AuthenticationFilter` 和 `DebugFilter` 代表具体的过滤器。

`InterceptingFilterDemo`，我们的演示类，将使用 `Client` 来演示拦截过滤器设计模式。

![拦截过滤器模式 UML 图](img/deb6a38748db6450f161982884ba7ab3.png)

## 步骤1

创建过滤器接口。

`过滤器.java`

```java
public interface Filter {
   public void execute(String request);
}
```

## 第2步

创建具体的过滤器。

`验证过滤器.java`

```java
public class AuthenticationFilter implements Filter {
   public void execute(String request){
      System.out.println("Authenticating request: " + request);
   }
}
```

`调试过滤器.java`

```java
public class DebugFilter implements Filter {
   public void execute(String request){
      System.out.println("request log: " + request);
   }
}
```

## 步骤3

创建目标。

`目标.java`

```java
public class Target {
   public void execute(String request){
      System.out.println("Executing request: " + request);
   }
}
```

## 步骤4

创建过滤器链。

`FilterChain.java`

```java
import java.util.ArrayList;
import java.util.List;

public class FilterChain {
   private List<Filter> filters = new ArrayList<Filter>();
   private Target target;

   public void addFilter(Filter filter){
      filters.add(filter);
   }

   public void execute(String request){
      for (Filter filter : filters) {
         filter.execute(request);
      }
      target.execute(request);
   }

   public void setTarget(Target target){
      this.target = target;
   }
}
```

## 步骤5

创建过滤器管理器。

`过滤器管理器.java`

```java
public class FilterManager {
   FilterChain filterChain;

   public FilterManager(Target target){
      filterChain = new FilterChain();
      filterChain.setTarget(target);
   }
   public void setFilter(Filter filter){
      filterChain.addFilter(filter);
   }

   public void filterRequest(String request){
      filterChain.execute(request);
   }
}
```

## 步骤6

创建客户端。

`客户端.java`

```java
public class Client {
   FilterManager filterManager;

   public void setFilterManager(FilterManager filterManager){
      this.filterManager = filterManager;
   }

   public void sendRequest(String request){
      filterManager.filterRequest(request);
   }
}
```

## 步骤7

使用 `客户端` 演示拦截过滤器设计模式。

`InterceptingFilterDemo.java`

```java
public class InterceptingFilterDemo {
   public static void main(String[] args) {
      FilterManager filterManager = new FilterManager(new Target());
      filterManager.setFilter(new AuthenticationFilter());
      filterManager.setFilter(new DebugFilter());

      Client client = new Client();
      client.setFilterManager(filterManager);
      client.sendRequest("HOME");
   }
}
```

## 步骤8

验证输出。

```
Authenticating request: HOME
request log: HOME
Executing request: HOME
```