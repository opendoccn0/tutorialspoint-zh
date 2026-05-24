# 函数重载

* * *

当我们有多个具有相同名称但参数不同的函数时，它们被称为重载。该技术用于增强程序的可读性。

有两种方法可以重载函数，即 -

*   具有不同数量的参数
*   具有不同的参数类型

当我们必须使用不同数量或类型的参数执行一项操作时，通常会进行函数重载。

## C++ 中的函数重载

以下示例显示了如何在 C++ 中完成函数重载，C++ 是一种面向对象的编程语言 -

[*现场演示*](http://tpcg.io/XbReqK) *```
#include <iostream> 
using namespace std;  
void addnum(int,int); 
void addnum(int,int,int); 

int main() {     
   addnum (5,5); 
   addnum (5,2,8); 
   return 0; 
} 

void addnum (int x, int y) {     
   cout<<"Integer number: "<<x+y<<endl; 
} 

void addnum (int x, int y, int z) {     
   cout<<"Float number: "<<x+y+z<<endl; 
}

```

它将产生以下输出 -

```
Integer number: 10 
Float number: 15 

```

## Erlang 中的函数重载

以下示例展示了如何在 Erlang（一种函数式编程语言）中执行函数重载 -

[*现场演示*](http://tpcg.io/9SVCk2) *```
-module(helloworld).  
-export([addnum/2,addnum/3,start/0]).   

addnum(X,Y) ->  
   Z = X+Y,  
   io:fwrite("~w~n",[Z]).  

addnum(X,Y,Z) ->  
   A = X+Y+Z,  
   io:fwrite("~w~n",[A]).  

start() ->
   addnum(5,5),     addnum(5,2,8). 

```

它将产生以下输出 -

```
10 
15 

```**