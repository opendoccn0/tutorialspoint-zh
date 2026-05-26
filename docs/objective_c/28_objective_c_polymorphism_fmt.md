# Objective-C 多态性

**多态性**这个词意味着有多种形式。通常，当存在类层次结构并且它们通过继承关联时，就会发生多态性。

Objective-C 多态性意味着对成员函数的调用将导致执行不同的函数，具体取决于调用该函数的对象的类型。

考虑这个例子，我们有一个 `Shape` 类，它为所有形状提供基本接口。`Square` 和 `Rectangle` 是从基类 `Shape` 派生的。

我们有 `printArea` 方法，它将展示 OOP 功能**多态性**。

[现场演示](http://tpcg.io/S0U6Xu)

```objective-c
#import <Foundation/Foundation.h>

@interface Shape : NSObject {
   CGFloat area;
}

- (void)printArea;
- (void)calculateArea;
@end

@implementation Shape
- (void)printArea {
   NSLog(@"The area is %f", area);
}

- (void)calculateArea {

}

@end

@interface Square : Shape {
   CGFloat length;
}

- (id)initWithSide:(CGFloat)side;
- (void)calculateArea;

@end

@implementation Square
- (id)initWithSide:(CGFloat)side {
   length = side;
   return self;
}

- (void)calculateArea {
   area = length * length;
}

- (void)printArea {
   NSLog(@"The area of square is %f", area);
}

@end

@interface Rectangle : Shape {
   CGFloat length;
   CGFloat breadth;
}

- (id)initWithLength:(CGFloat)rLength andBreadth:(CGFloat)rBreadth;
@end

@implementation Rectangle
- (id)initWithLength:(CGFloat)rLength andBreadth:(CGFloat)rBreadth {
   length = rLength;
   breadth = rBreadth;
   return self;
}

- (void)calculateArea {
   area = length * breadth;
}

@end

int main(int argc, const char * argv[]) {
   NSAutoreleasePool * pool = [[NSAutoreleasePool alloc] init];
   Shape *square = [[Square alloc]initWithSide:10.0];
   [square calculateArea];
   [square printArea];
   Shape *rect = [[Rectangle alloc]
   initWithLength:10.0 andBreadth:5.0];
   [rect calculateArea];
   [rect printArea];        
   [pool drain];
   return 0;
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
2013-09-22 21:21:50.785 Polymorphism[358:303] The area of square is 100.000000
2013-09-22 21:21:50.786 Polymorphism[358:303] The area is 50.000000
```

在上面的示例中，根据方法 `calculateArea` 和 `printArea` 的可用性，要么执行基类中的方法，要么执行派生类中的方法。

多态性根据两个类的方法实现来处理基类和派生类之间方法的切换。