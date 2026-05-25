# Objective-C 块

* * *

Objective-C 类定义了一个将数据与相关Behave组合在一起的对象。有时，仅表示单个任务或Behave单元是有意义的，而不是方法的集合。

块是添加到 C、Objective-C 和 C++ 中的语言级功能，它允许您创建不同的代码段，这些代码段可以像值一样传递给方法或函数。块是 Objective-C 对象，这意味着它们可以添加到 NSArray 或 NSDictionary 等集合中。它们还能够从封闭范围捕获值，这使得它们类似于其他编程语言中的闭包或 lambda

## 简单的块声明语法

```
returntype (^blockName)(argumentType);

```

简单的块实现

```
returntype (^blockName)(argumentType)= ^{
};

```

这是一个简单的例子

```
void (^simpleBlock)(void) = ^{
   NSLog(@"This is a block");
};

```

我们可以使用调用该块

```
simpleBlock();

```

## 块接受参数和返回值

块也可以像方法和函数一样接受参数并返回值。

这是一个简单的示例，用于实现和调用带有参数和返回值的块。

```
double (^multiplyTwoValues)(double, double) = 
   ^(double firstValue, double secondValue) {
      return firstValue * secondValue;
   };

double result = multiplyTwoValues(2,4); 
NSLog(@"The result is %f", result);

```

## 使用类型定义的块

这是一个在块中使用 typedef 的简单示例。请注意，此示例目前**无法**在**在线编译器上运行。**使用**XCode**来运行相同的内容。

```
#import <Foundation/Foundation.h>

typedef void (^CompletionBlock)();
@interface SampleClass:NSObject
- (void)performActionWithCompletion:(CompletionBlock)completionBlock;
@end

@implementation SampleClass

- (void)performActionWithCompletion:(CompletionBlock)completionBlock {

   NSLog(@"Action Performed");
   completionBlock();
}

@end

int main() {

   /* my first program in Objective-C */
   SampleClass *sampleClass = [[SampleClass alloc]init];
   [sampleClass performActionWithCompletion:^{
      NSLog(@"Completion is called to intimate action is performed.");
   }];

   return 0;
}

```

让我们编译并执行它，它将产生以下结果 -

```
2013-09-10 08:13:57.155 demo[284:303] Action Performed
2013-09-10 08:13:57.157 demo[284:303] Completion is called to intimate action is performed.

```

块在iOS应用程序和Mac OS X中使用较多。因此了解块的用法更为重要。