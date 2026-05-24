# 函数式编程 - 通过引用调用

* * *

在按引用调用中，**原始值发生了变化**，因为我们传递了参数的引用地址。实际参数和形式参数共享相同的地址空间，因此函数内部值的任何更改都会反映在函数内部和外部。

## C++ 中的引用调用

以下程序显示了 C++ 中按值调用的工作原理 -

[*现场演示*](http://tpcg.io/mJYh2r) *```
#include <iostream> 
using namespace std; 

void swap(int *a, int *b) {    
   int temp; 
   temp = *a; 
   *a = *b; 
   *b = temp; 
   cout<<"\n"<<"value of a inside the function: "<<*a; 
   cout<<"\n"<<"value of b inside the function: "<<*b; 
}  
int main() {     
   int a = 50, b = 75;   
   cout<<"\n"<<"value of a before sending to function: "<<a; 
   cout<<"\n"<<"value of b before sending to function: "<<b; 
   swap(&a, &b);  // passing value to function 
   cout<<"\n"<<"value of a after sending to function: "<<a; 
   cout<<"\n"<<"value of b after sending to function: "<<b; 
   return 0;   
}

```

它将产生以下输出 -

```
value of a before sending to function:  50 
value of b before sending to function:  75 
value of a inside the function:  75 
value of b inside the function: 50 
value of a after sending to function:  75 
value of b after sending to function:  50 

```

## Python 中的引用调用

以下程序显示了 Python 中按值调用的工作原理 -

[*现场演示*](http://tpcg.io/QcQLzK) *```
def swap(a,b): 
   t = a; 
   a = b; 
   b = t; 
   print "value of a inside the function: :",a 
   print "value of b inside the function: ",b 
   return(a,b) 

# Now we can call swap function 
a = 50 
b =75 
print "value of a before sending to function: ",a 
print "value of b before sending to function: ",b 
x = swap(a,b) 
print "value of a after sending to function: ", x[0] 
print "value of b after sending to function: ",x[1] 

```

它将产生以下输出 -

```
value of a before sending to function:  50 
value of b before sending to function:  75 
value of a inside the function:  75 
value of b inside the function:  50 
value of a after sending to function:  75 
value of b after sending to function:  50  

```**