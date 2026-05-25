# 责任链模式

顾名思义，责任链模式为请求创建接收者对象链。此模式根据请求类型将请求的发送者和接收者解耦。这种模式属于Behave模式。

在此模式中，通常每个接收器都包含对另一个接收器的引用。如果一个对象无法处理该请求，则会将其传递给下一个接收者，依此类推。

## 执行

我们创建了一个具有日志记录级别的抽象类`AbstractLogger`。然后我们创建了三种类型的记录器来扩展`AbstractLogger`。每个记录器都会检查消息的级别，并相应地进行打印，否则不会打印并将消息传递给下一个记录器。

![责任链模式 UML 图](img/706517bfcc20c38c074fc91574dd33a9.png)

## 步骤1

创建一个抽象记录器类。

*AbstractLogger.java*

```java
public abstract class AbstractLogger {
   public static int INFO = 1;
   public static int DEBUG = 2;
   public static int ERROR = 3;

   protected int level;

   //next element in chain or responsibility
   protected AbstractLogger nextLogger;

   public void setNextLogger(AbstractLogger nextLogger){
      this.nextLogger = nextLogger;
   }

   public void logMessage(int level, String message){
      if(this.level <= level){
         write(message);
      }
      if(nextLogger !=null){
         nextLogger.logMessage(level, message);
      }
   }

   abstract protected void write(String message);

}
```

## 步骤2

创建扩展记录器的具体类。

*ConsoleLogger.java*

```java
public class ConsoleLogger extends AbstractLogger {

   public ConsoleLogger(int level){
      this.level = level;
   }

   @Override
   protected void write(String message) {		
      System.out.println("Standard Console::Logger: " + message);
   }
}
```

*ErrorLogger.java*

```java
public class ErrorLogger extends AbstractLogger {

   public ErrorLogger(int level){
      this.level = level;
   }

   @Override
   protected void write(String message) {		
      System.out.println("Error Console::Logger: " + message);
   }
}
```

*FileLogger.java*

```java
public class FileLogger extends AbstractLogger {

   public FileLogger(int level){
      this.level = level;
   }

   @Override
   protected void write(String message) {		
      System.out.println("File::Logger: " + message);
   }
}
```

## 步骤3

创建不同类型的记录器。为它们分配错误级别并在每个记录器中设置下一个记录器。每个记录器中的下一个记录器代表链的一部分。

*ChainPatternDemo.java*

```java
public class ChainPatternDemo {

   private static AbstractLogger getChainOfLoggers(){

      AbstractLogger errorLogger = new ErrorLogger(AbstractLogger.ERROR);
      AbstractLogger fileLogger = new FileLogger(AbstractLogger.DEBUG);
      AbstractLogger consoleLogger = new ConsoleLogger(AbstractLogger.INFO);

      errorLogger.setNextLogger(fileLogger);
      fileLogger.setNextLogger(consoleLogger);

      return errorLogger;	
   }

   public static void main(String[] args) {
      AbstractLogger loggerChain = getChainOfLoggers();

      loggerChain.logMessage(AbstractLogger.INFO, 
         "This is an information.");

      loggerChain.logMessage(AbstractLogger.DEBUG, 
         "This is an debug level information.");

      loggerChain.logMessage(AbstractLogger.ERROR, 
         "This is an error information.");
   }
}
```

## 步骤4

验证输出。

```
Standard Console::Logger: This is an information.
File::Logger: This is an debug level information.
Standard Console::Logger: This is an debug level information.
Error Console::Logger: This is an error information.
File::Logger: This is an error information.
Standard Console::Logger: This is an error information.
```