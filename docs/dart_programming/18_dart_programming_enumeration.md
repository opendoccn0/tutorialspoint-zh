# Dart 编程 - 枚举

* * *

枚举用于定义命名常量值。枚举类型是使用**enum**关键字声明的。

## 句法

```
enum enum_name {  
   enumeration list 
}

```

在哪里，

*   enum_name*指定*枚举类型名称
*   *枚举列表*是逗号分隔的标识符列表

枚举列表中的每个符号都代表一个整数值，该值比其前面的符号大 1。默认情况下，第一个枚举符号的值为0。

### 例如

```
enum Status { 
   none, 
   running, 
   stopped, 
   paused 
}

```

## 例子

[*现场演示*](http://tpcg.io/pCFjxA) *```
enum Status { 
   none, 
   running, 
   stopped, 
   paused 
}  
void main() { 
   print(Status.values); 
   Status.values.forEach((v) => print('value: $v, index: ${v.index}'));
   print('running: ${Status.running}, ${Status.running.index}'); 
   print('running index: ${Status.values[1]}'); 
}

```

它将产生以下**输出**-

```
[Status.none, Status.running, Status.stopped, Status.paused] 
value: Status.none, index: 0 
value: Status.running, index: 1 
value: Status.stopped, index: 2 
value: Status.paused, index: 3 
running: Status.running, 1 
running index: Status.running 

```*