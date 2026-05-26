# Java 泛型 - 通配符使用指南

通配符可以通过三种方式使用 -

*   `上限通配符` - `? extends 类型`。
*   `下界通配符` - `? super 类型`。
*   `无界通配符` - `?`

为了确定哪种类型的通配符最适合条件，我们首先将传递给方法的参数类型分类为`输入`和`输出`参数。

*   `in 变量` - `in` 变量向代码提供数据。例如，`copy(src, dest)`。这里 `src` 充当要复制的数据的变量。
*   `out 变量` - `out` 变量保存由代码更新的数据。例如，`copy(src, dest)`。这里 `dest` 充当已复制数据的变量。

## 通配符指南

*   `上限通配符` - 如果变量属于`in`类别，则使用带有通配符的 `extends` 关键字。
*   `下界通配符` - 如果变量不属于`out`类别，则使用带有通配符的 `super` 关键字。
*   `无界通配符` - 如果可以使用 `Object` 类方法访问变量，则使用无界通配符。
*   `无通配符` - 如果代码正在访问`in`和`out`类别中的变量，则不要使用通配符。

## 例子

以下示例说明了上述概念。

[现场演示](http://tpcg.io/IyR6cZ)

```java
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.List;

public class GenericsTester {

   //Upper bound wildcard
   //in category
   public static void deleteCat(List<? extends Cat> catList, Cat cat) {
      catList.remove(cat);
      System.out.println("Cat Removed");
   }

   //Lower bound wildcard
   //out category
   public static void addCat(List<? super RedCat> catList) {
      catList.add(new RedCat("Red Cat"));
      System.out.println("Cat Added");
   }

   //Unbounded wildcard
   //Using Object method toString()
   public static void printAll(List<?> list) {
      for (Object item : list)
         System.out.println(item + " ");
   }

   public static void main(String[] args) {

      List<Animal> animalList= new ArrayList<Animal>();
      List<RedCat> redCatList= new ArrayList<RedCat>();

      //add list of super class Animal of Cat class
      addCat(animalList);
      //add list of Cat class
      addCat(redCatList);  
      addCat(redCatList);

      //print all animals
      printAll(animalList);
      printAll(redCatList);

      Cat cat = redCatList.get(0);
      //delete cat
      deleteCat(redCatList, cat);
      printAll(redCatList); 
   }
}

class Animal {
   String name;
   Animal(String name) { 
      this.name = name;
   }
   public String toString() { 
      return name;
   }
}

class Cat extends Animal { 
   Cat(String name) {
      super(name);
   }
}

class RedCat extends Cat {
   RedCat(String name) {
      super(name);
   }
}

class Dog extends Animal {
   Dog(String name) {
      super(name);
   }
}
```

这将产生以下结果 -

```
Cat Added
Cat Added
Cat Added
Red Cat 
Red Cat 
Red Cat 
Cat Removed
Red Cat
```