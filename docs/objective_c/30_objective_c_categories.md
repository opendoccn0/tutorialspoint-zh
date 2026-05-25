# Objective-C 类别

* * *

有时，您可能会发现希望通过添加仅在某些情况下有用的Behave来扩展现有类。为了向现有类添加此类扩展，Objective-C 提供了**类别**和**扩展**。

如果您需要向现有类添加方法（也许是为了添加功能以便更轻松地在您自己的应用程序中执行某些操作），最简单的方法是使用类别。

声明类别的语法使用@interface关键字，就像标准的Objective-C类描述一样，但不指示任何从子类的继承。相反，它在括号中指定类别的名称，如下所示 -

```
@interface ClassName (CategoryName)

@end

```

## 品类特征

*   即使您没有原始的实现源代码，也可以为任何类声明类别。

*   您在类别中声明的任何方法都将可供原始类的所有实例以及原始类的任何子类使用。

*   在运行时，类别添加的方法和原始类实现的方法没有区别。

现在，让我们看一下类别实现示例。让我们向 Cocoa 类 NSString 添加一个类别。这个类别将使我们能够添加一个新方法 getCopyRightString ，它可以帮助我们返回版权字符串。如下所示。

[*现场演示*](http://tpcg.io/MDiNyW) *```
#import <Foundation/Foundation.h>

@interface NSString(MyAdditions)
+(NSString *)getCopyRightString;
@end

@implementation NSString(MyAdditions)

+(NSString *)getCopyRightString {
   return @"Copyright TutorialsPoint.com 2013";
}

@end

int main(int argc, const char * argv[]) {
   NSAutoreleasePool * pool = [[NSAutoreleasePool alloc] init];
   NSString *copyrightString = [NSString getCopyRightString];
   NSLog(@"Accessing Category: %@",copyrightString);

   [pool drain];
   return 0;
}

```

现在，当我们编译并运行该程序时，我们将得到以下结果。

```
2013-09-22 21:19:12.125 Categories[340:303] Accessing Category: Copyright TutorialsPoint.com 2013

```

即使类别添加的任何方法都可供该类及其子类的所有实例使用，您仍需要在希望使用其他方法的任何源代码文件中导入类别头文件，否则您将遇到编译器警告和错误。

在我们的示例中，由于我们只有一个类，因此我们没有包含任何头文件，在这种情况下，我们应该包含上面所说的头文件。*