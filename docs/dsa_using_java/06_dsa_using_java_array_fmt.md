# 使用 Java 的 DSA - 数组

## 数组基础知识

数组是一个可以容纳固定数量的项目的容器，并且这些项目应该具有相同的类型。大多数数据结构都使用数组来实现其算法。以下是理解数组概念的重要术语

*   **元素**- 存储在数组中的每个项目称为元素。
*   **索引**- 数组中元素的每个位置都有一个数字索引，用于标识该元素。

## 数组表示

![大批](img/31eb0c3e4d76574d77bc87e965f4db2f.png)

根据上图所示，以下是需要考虑的要点。

*   索引从0开始。
*   数组长度为8，这意味着它可以存储8个元素。
*   每个元素都可以通过其索引来访问。例如，我们可以将索引 6 处的元素获取为 9。

## 基本操作

以下是数组支持的基本操作。

*   **插入**- 在给定索引处添加一个元素。
*   **删除**- 删除给定索引处的元素。
*   **搜索**- 使用给定索引或按值搜索元素。
*   **更新**- 更新给定索引处的元素。

在java中，当用大小初始化数组时，它会按以下顺序为其元素分配默认值。

| 数据类型 | 默认值 |
| --- | --- |
| 字节 | 0 |
| 短的 | 0 |
| 整数 | 0 |
| 长的 | 0升 |
| 漂浮 | 0.0f |
| 双倍的 | 0.0天 |
| 字符 | '\u0000' |
| 布尔值 | 错误的 |
| 目的 | 无效的 |

## 演示

```java
package com.tutorialspoint.array;

public class ArrayDemo {
   public static void main(String[] args){

      // Declare an array 
      int intArray[];

      // Initialize an array of 8 int
      // set aside memory of 8 int 
      intArray = new int[8];

      System.out.println("Array before adding data.");

      // Display elements of an array.
      display(intArray);     

      // Operation : Insertion 
      // Add elements in the array 
      for(int i = 0; i< intArray.length; i++)
      {
         // place value of i at index i. 
         System.out.println("Adding "+i+" at index "+i);
         intArray[i] = i;
      }         
      System.out.println();

      System.out.println("Array after adding data.");
      display(intArray);

      // Operation : Insertion 
      // Element at any location can be updated directly 
      int index = 5;
      intArray[index] = 10;

      System.out.println("Array after updating element at index " + index);
      display(intArray);

      // Operation : Search using index
      // Search an element using index.
      System.out.println("Data at index " + index + ": "+ intArray[index]);

      // Operation : Search using value
      // Search an element using value.
      int value = 4;
      for(int i = 0; i< intArray.length; i++)
      {
         if(intArray[i] == value ){
            System.out.println(value + " Found at index "+i);
            break;
         }
      }         
      System.out.println("Data at index " + index + ": "+ intArray[index]);
   }

   private static void display(int[] intArray){
      System.out.print("Array : [");
      for(int i = 0; i< intArray.length; i++)
      {
         // display value of element at index i. 
         System.out.print(" "+intArray[i]);
      }
      System.out.println(" ]");
      System.out.println();
   }
}
```

如果我们编译并运行上面的程序，那么它将产生以下结果 -

```
Array before adding data.
Array : [ 0 0 0 0 0 0 0 0 ]

Adding 0 at index 0
Adding 1 at index 1
Adding 2 at index 2
Adding 3 at index 3
Adding 4 at index 4
Adding 5 at index 5
Adding 6 at index 6
Adding 7 at index 7

Array after adding data.
Array : [ 0 1 2 3 4 5 6 7 ]

Array after updating element at index 5
Array : [ 0 1 2 3 4 10 6 7 ]

Data at index 5: 10
4 Found at index: 4
```