# Objective-C 继承

* * *

面向对象编程中最重要的概念之一是继承。继承允许我们根据另一个类来定义一个类，这使得创建和维护应用程序变得更加容易。这也提供了重用代码功能和快速实施时间的机会。

创建类时，程序员可以指定新类继承现有类的成员，而不是编写全新的数据成员和成员函数。这个现有的类称为**基**类，新的类称为**派生**类。

继承的思想实现了**一种**关系。例如，哺乳动物是动物，狗是哺乳动物，因此狗也是动物，等等。

## 基类和派生类

Objective-C只允许多级继承，即它只能有一个基类，但允许多级继承。Objective-C 中的所有类均派生自超类**NSObject**。

```
@interface derived-class: base-class

```

考虑基类**Person**及其派生类**Employee**，如下所示 -

[*现场演示*](http://tpcg.io/qplI7B) *```
#import <Foundation/Foundation.h>

@interface Person : NSObject {
   NSString *personName;
   NSInteger personAge;
}

- (id)initWithName:(NSString *)name andAge:(NSInteger)age;
- (void)print;

@end

@implementation Person

- (id)initWithName:(NSString *)name andAge:(NSInteger)age {
   personName = name;
   personAge = age;
   return self;
}

- (void)print {
   NSLog(@"Name: %@", personName);
   NSLog(@"Age: %ld", personAge);
}

@end

@interface Employee : Person {
   NSString *employeeEducation;
}

- (id)initWithName:(NSString *)name andAge:(NSInteger)age 
  andEducation:(NSString *)education;
- (void)print;
@end

@implementation Employee

- (id)initWithName:(NSString *)name andAge:(NSInteger)age 
   andEducation: (NSString *)education {
      personName = name;
      personAge = age;
      employeeEducation = education;
      return self;
   }

- (void)print {
   NSLog(@"Name: %@", personName);
   NSLog(@"Age: %ld", personAge);
   NSLog(@"Education: %@", employeeEducation);
}

@end

int main(int argc, const char * argv[]) {
   NSAutoreleasePool * pool = [[NSAutoreleasePool alloc] init];        
   NSLog(@"Base class Person Object");
   Person *person = [[Person alloc]initWithName:@"Raj" andAge:5];
   [person print];
   NSLog(@"Inherited Class Employee Object");
   Employee *employee = [[Employee alloc]initWithName:@"Raj" 
   andAge:5 andEducation:@"MBA"];
   [employee print];        
   [pool drain];
   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
2013-09-22 21:20:09.842 Inheritance[349:303] Base class Person Object
2013-09-22 21:20:09.844 Inheritance[349:303] Name: Raj
2013-09-22 21:20:09.844 Inheritance[349:303] Age: 5
2013-09-22 21:20:09.845 Inheritance[349:303] Inherited Class Employee Object
2013-09-22 21:20:09.845 Inheritance[349:303] Name: Raj
2013-09-22 21:20:09.846 Inheritance[349:303] Age: 5
2013-09-22 21:20:09.846 Inheritance[349:303] Education: MBA

```

## 访问控制和继承

如果派生类在接口类中定义，则派生类可以访问其基类的所有私有成员，但不能访问实现文件中定义的私有成员。

我们可以根据谁可以访问它们来总结不同的访问类型，如下所示 -

派生类继承所有基类方法和变量，但以下例外 -

*   在扩展的帮助下在实现文件中声明的变量不可访问。

*   无法访问在扩展的帮助下在实现文件中声明的方法。

*   如果继承类实现了基类中的方法，则执行派生类中的方法。*