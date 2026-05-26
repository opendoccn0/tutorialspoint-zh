# Groovy - 元对象编程

元对象编程或 MOP 可用于动态调用方法，也可动态创建类和方法。

那么这是什么意思？让我们考虑一个名为 `Student` 的类，它是一个没有成员变量或方法的空类。假设您必须在此类上调用以下语句。

```
Def myStudent = new Student() 
myStudent.Name = ”Joe”; 
myStudent.Display()
```

现在在元对象编程中，即使类没有成员变量 `Name` 或方法 `Display()`，上面的代码仍然可以工作。

这怎么行？好吧，为了解决这个问题，必须实现 `GroovyInterceptable` 接口来挂钩 Groovy 的执行过程。以下是该接口可用的方法。

```
Public interface GroovyInterceptable { 
   Public object invokeMethod(String methodName, Object args) 
   Public object getproperty(String propertyName) 
   Public object setProperty(String propertyName, Object newValue) 
   Public MetaClass getMetaClass() 
   Public void setMetaClass(MetaClass metaClass) 
}
```

因此，在上面的接口描述中，假设如果您必须实现 `invokeMethod()`，那么将为每个存在或不存在的方法调用它。

## 缺少属性

因此，让我们看一个示例，了解如何针对缺失的属性实现元对象编程。以下代码应注意以下关键事项。

*   `Student` 类没有定义名为 `Name` 或 `ID` 的成员变量。
*   `Student` 类实现了 `GroovyInterceptable` 接口。
*   有一个名为 `dynamicProps` 的参数，它将用于保存动态创建的成员变量的值。
*   已实现 `getproperty` 和 `setproperty` 方法以在运行时获取和设置类的属性值。

[现场演示](http://tpcg.io/gJloXe)

```
class Example {
   static void main(String[] args) {
      Student mst = new Student();
      mst.Name = "Joe";
      mst.ID = 1;

      println(mst.Name);
      println(mst.ID);
   }
}

class Student implements GroovyInterceptable { 
   protected dynamicProps=[:]

   void setProperty(String pName,val) {
      dynamicProps[pName] = val
   }

   def getProperty(String pName) {
      dynamicProps[pName]
   } 
} 
```

以下代码的输出将是 -

```
Joe 
```

## 缺少方法

因此，让我们看一个示例，了解如何针对缺失的属性实现元对象编程。关于以下代码，应注意以下关键事项 -

*   `Student` 类现在实现了 `invokeMethod` 方法，无论该方法是否存在都会调用该方法。

[现场演示](http://tpcg.io/UPpg3o)

```
class Example {
   static void main(String[] args) {
      Student mst = new Student();
      mst.Name = "Joe";
      mst.ID = 1;

      println(mst.Name);
      println(mst.ID);
      mst.AddMarks();
   } 
}

class Student implements GroovyInterceptable {
   protected dynamicProps = [:]  

   void setProperty(String pName, val) {
      dynamicProps[pName] = val
   } 

   def getProperty(String pName) {
      dynamicProps[pName]
   }

   def invokeMethod(String name, Object args) {
      return "called invokeMethod $name $args"
   }
}
```

以下代码的输出如下所示。请注意，即使 `Display` 方法不存在，也不会出现缺少 Method Exception 的错误。

```
Joe 
```

## 元类

此功能与 `MetaClass` 实现相关。在默认实现中，您可以访问字段而无需调用其 getter 和 setter。下面的示例展示了如何通过使用 `metaClass` 函数来更改类中私有变量的值。

[现场演示](http://tpcg.io/7JlnHt)

```
class Example {
   static void main(String[] args) {
      Student mst = new Student();
      println mst.getName()
      mst.metaClass.setAttribute(mst, 'name', 'Mark')
      println mst.getName()
   } 
} 

class Student {
   private String name = "Joe";

   public String getName() {
      return this.name;
   } 
}
```

以下代码的输出将是 -

```
Joe 
Mark
```

## 方法缺失

Groovy 支持 `methodMissing` 的概念。此方法与 `invokeMethod` 的不同之处在于，仅在方法分派失败、找不到给定名称和/或给定参数的方法时才调用它。以下示例显示了如何使用 Missing 方法。

[现场演示](http://tpcg.io/jyIotV)

```
class Example {
   static void main(String[] args) {
      Student mst = new Student();
      mst.Name = "Joe";
      mst.ID = 1;

      println(mst.Name);
      println(mst.ID);
      mst.AddMarks();
   } 
} 

class Student implements GroovyInterceptable {
   protected dynamicProps = [:]  

   void setProperty(String pName, val) {
      dynamicProps[pName] = val
   }

   def getProperty(String pName) {
      dynamicProps[pName]
   }

   def methodMissing(String name, def args) {         
      println "Missing method"
   }  
}
```

以下代码的输出将是 -

```
Joe 

Missing method 
```