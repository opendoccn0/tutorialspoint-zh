# 设计模式-复合实体模式

EJB持久化机制中使用了复合实体模式。复合实体是表示对象图的 EJB 实体 bean。当更新组合实体时，内部相关对象 bean 会自动更新，由 EJB 实体 bean 管理。以下是复合实体 Bean 的参与者。

*   `复合实体` - 它是主要实体 bean。它可以是粗粒度的，也可以包含用于持久性目的的粗粒度对象。
*   `粗粒度对象` - 该对象包含依赖对象。它有自己的生命周期，也管理依赖对象的生命周期。
*   `依赖对象` - 依赖对象是其持久生命周期依赖于粗粒度对象的对象。
*   `策略` - 策略表示如何实现复合实体。

## 执行

我们将创建充当 `CompositeEntity` 的 `CompositeEntity` 对象。`CoarseGrainedObject` 将是一个包含依赖对象的类。`CompositeEntityPatternDemo`，我们的演示类将使用 `Client` 类来演示复合实体模式的使用。

![复合实体模式 UML 图](img/e305f47224c51eb020760c12355fbe4b.png)

## 步骤1

创建依赖对象。

*DependentObject1.java*

```java
public class DependentObject1 {

   private String data;

   public void setData(String data){
      this.data = data; 
   } 

   public String getData(){
      return data;
   }
}
```

*DependentObject2.java*

```java
public class DependentObject2 {

   private String data;

   public void setData(String data){
      this.data = data; 
   } 

   public String getData(){
      return data;
   }
}
```

## 步骤2

创建粗粒度对象。

*CoarseGrainedObject.java*

```java
public class CoarseGrainedObject {
   DependentObject1 do1 = new DependentObject1();
   DependentObject2 do2 = new DependentObject2();

   public void setData(String data1, String data2){
      do1.setData(data1);
      do2.setData(data2);
   }

   public String[] getData(){
      return new String[] {do1.getData(),do2.getData()};
   }
}
```

## 步骤3

创建复合实体。

*CompositeEntity.java*

```java
public class CompositeEntity {
   private CoarseGrainedObject cgo = new CoarseGrainedObject();

   public void setData(String data1, String data2){
      cgo.setData(data1, data2);
   }

   public String[] getData(){
      return cgo.getData();
   }
}
```

## 步骤4

创建 `Client` 类以使用复合实体。

*Client.java*

```java
public class Client {
   private CompositeEntity compositeEntity = new CompositeEntity();

   public void printData(){

      for (int i = 0; i < compositeEntity.getData().length; i++) {
         System.out.println("Data: " + compositeEntity.getData()[i]);
      }
   }

   public void setData(String data1, String data2){
      compositeEntity.setData(data1, data2);
   }
}
```

## 步骤5

使用 `Client` 演示复合实体设计模式的用法。

*CompositeEntityPatternDemo.java*

```java
public class CompositeEntityPatternDemo {
   public static void main(String[] args) {

       Client client = new Client();
       client.setData("Test", "Data");
       client.printData();
       client.setData("Second Test", "Data1");
       client.printData();
   }
}
```

## 步骤6

验证输出。

```
Data: Test
Data: Data
Data: Second Test
Data: Data1
```