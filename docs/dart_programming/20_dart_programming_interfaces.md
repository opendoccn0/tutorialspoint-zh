# Dart 编程 - 接口

* * *

接口定义任何**实体**必须遵守的语法。接口定义了对象上可用的一组方法。Dart 没有声明接口的语法。类声明本身就是 Dart 中的接口。

**类**应该使用implements关键字才能使用接口。实现类必须提供所实现接口的所有功能的具体实现。换句话说，类必须重新定义它希望实现的接口中的每个函数。

### 语法：实现接口

```
class identifier implements interface_name

```

### 例子

在下面的程序中，我们声明一个**Printer**类。ConsolePrinter类实现**Printer类的隐****式**接口声明。main函数使用**new关键字创建****ConsolePrinter类****的**对象。该对象用于调用**ConsolePrinter**类中定义的函数**print_data**。

******[*现场演示*](http://tpcg.io/ieffvV) *```
void main() { 
   ConsolePrinter cp= new ConsolePrinter(); 
   cp.print_data(); 
}  
class Printer { 
   void print_data() { 
      print("__________Printing Data__________"); 
   } 
}  
class ConsolePrinter implements Printer { 
   void print_data() {  
      print("__________Printing to Console__________"); 
   } 
} 

```

它应该产生以下**输出**-

```
__________Printing to Console__________

```

## 实现多个接口

一个类可以实现多个接口。接口之间用逗号分隔。其**语法**如下 -

```
class identifier implements interface-1,interface_2,interface_4…….

```

以下**示例**展示了如何在 Dart 中实现多个接口 -

[*现场演示*](http://tpcg.io/G1BVmE) *```
void main() { 
   Calculator c = new Calculator(); 
   print("The gross total : ${c.ret_tot()}"); 
   print("Discount :${c.ret_dis()}"); 
}  
class Calculate_Total { 
   int ret_tot() {} 
}  
class Calculate_Discount { 
   int ret_dis() {} 
}
class Calculator  implements Calculate_Total,Calculate_Discount { 
   int ret_tot() { 
      return 1000; 
   } 
   int ret_dis() { 
      return 50; 
   } 
}

```

它应该产生以下**输出**-

```
The gross total: 1000 
Discount:50 

```********