# 设计模式-迭代器模式

迭代器模式是Java和.Net编程环境中非常常用的设计模式。此模式用于获取一种以顺序方式访问集合对象的元素的方法，而无需知道其底层表示。

迭代器模式属于Behave模式类别。

## 执行

我们将创建一个讲述导航方法的`Iterator`接口和一个重新运行迭代器的`Container`接口。实现`Container`接口的具体类将负责实现`Iterator`接口并使用它。

`IteratorPatternDemo`，我们的演示类将使用`NamesRepository`，这是一个具体的类实现，用于打印作为集合存储在`NamesRepository`中的`Names`。

![迭代器模式 UML 图](img/f846ff60bc578d59c2d61175b16356b2.png)

## 步骤1

创建接口。

*迭代器.java*

```java
public interface Iterator {
   public boolean hasNext();
   public Object next();
}
```

*容器.java*

```java
public interface Container {
   public Iterator getIterator();
}
```

## 第2步

创建实现`Container`接口的具体类。该类具有实现`Iterator`接口的内部类`NameIterator`。

*名称存储库.java*

```java
public class NameRepository implements Container {
   public String names[] = {"Robert" , "John" ,"Julie" , "Lora"};

   @Override
   public Iterator getIterator() {
      return new NameIterator();
   }

   private class NameIterator implements Iterator {

      int index;

      @Override
      public boolean hasNext() {

         if(index < names.length){
            return true;
         }
         return false;
      }

      @Override
      public Object next() {

         if(this.hasNext()){
            return names[index++];
         }
         return null;
      }		
   }
}
```

## 步骤3

使用`NameRepository`获取迭代器并打印名称。

*迭代器模式演示.java*

```java
public class IteratorPatternDemo {

   public static void main(String[] args) {
      NameRepository namesRepository = new NameRepository();

      for(Iterator iter = namesRepository.getIterator(); iter.hasNext();){
         String name = (String)iter.next();
         System.out.println("Name : " + name);
      } 	
   }
}
```

## 步骤4

验证输出。

```
Name : Robert
Name : John
Name : Julie
Name : Lora
```