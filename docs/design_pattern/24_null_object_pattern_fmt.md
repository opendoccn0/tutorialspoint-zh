# 设计模式-空对象模式

在空对象模式中，空对象代替了对空对象实例的检查。`Null` 对象反映了一种不执行任何操作的关系，而不是检查是否为空值。此类 `Null` 对象还可用于在数据不可用时提供默认行为。

在空对象模式中，我们创建一个指定要完成的各种操作的抽象类，扩展该类的具体类，以及一个提供该类的不执行任何操作的空对象类，并且将在我们需要检查空值的地方无缝使用。

## 执行

我们将创建一个定义操作的 `AbstractCustomer` 抽象类。这里是客户的名称和扩展 `AbstractCustomer` 类的具体类。创建工厂类 `CustomerFactory` 以根据传递给它的客户名称返回 `RealCustomer` 或 `NullCustomer` 对象。

`NullPatternDemo`，我们的演示类，将使用 `CustomerFactory` 来演示空对象模式的使用。

![空对象模式 UML 图](img/431639365e450c65306e7a2096871879.png)

## 步骤1

创建一个抽象类。

### 抽象客户.java

```java
public abstract class AbstractCustomer {
   protected String name;
   public abstract boolean isNil();
   public abstract String getName();
}
```

## 步骤2

创建扩展上述类的具体类。

### 真实客户.java

```java
public class RealCustomer extends AbstractCustomer {

   public RealCustomer(String name) {
      this.name = name;		
   }

   @Override
   public String getName() {
      return name;
   }

   @Override
   public boolean isNil() {
      return false;
   }
}
```

### 空客户.java

```java
public class NullCustomer extends AbstractCustomer {

   @Override
   public String getName() {
      return "Not Available in Customer Database";
   }

   @Override
   public boolean isNil() {
      return true;
   }
}
```

## 步骤3

创建 `CustomerFactory` 类。

### 客户工厂.java

```java
public class CustomerFactory {

   public static final String[] names = {"Rob", "Joe", "Julie"};

   public static AbstractCustomer getCustomer(String name){

      for (int i = 0; i < names.length; i++) {
         if (names[i].equalsIgnoreCase(name)){
            return new RealCustomer(name);
         }
      }
      return new NullCustomer();
   }
}
```

## 步骤4

使用 `CustomerFactory` 根据传递给它的客户名称获取 `RealCustomer` 或 `NullCustomer` 对象。

### NullPatternDemo.java

```java
public class NullPatternDemo {
   public static void main(String[] args) {

      AbstractCustomer customer1 = CustomerFactory.getCustomer("Rob");
      AbstractCustomer customer2 = CustomerFactory.getCustomer("Bob");
      AbstractCustomer customer3 = CustomerFactory.getCustomer("Julie");
      AbstractCustomer customer4 = CustomerFactory.getCustomer("Laura");

      System.out.println("Customers");
      System.out.println(customer1.getName());
      System.out.println(customer2.getName());
      System.out.println(customer3.getName());
      System.out.println(customer4.getName());
   }
}
```

## 步骤5

验证输出。

```
Customers
Rob
Not Available in Customer Database
Julie
Not Available in Customer Database
```