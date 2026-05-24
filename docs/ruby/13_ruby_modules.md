# Ruby - 模块和 Mixins

* * *

模块是将方法、类和常量组合在一起的一种方式。模块给您带来两大好处。

*   模块提供*命名空间*并防止名称冲突。

*   模块实现*mixin*工具。

模块定义了一个命名空间，一个沙箱，您的方法和常量可以在其中运行，而不必担心被其他方法和常量踩到。

## 句法

```
module Identifier
   statement1
   statement2
   ...........
end

```

模块常量的命名就像类常量一样，以大写字母开头。方法定义看起来也很相似：模块方法的定义就像类方法一样。

与类方法一样，您可以通过在其名称前加上模块名称和句点来调用模块方法，并使用模块名称和两个冒号引用常量。

### 例子

```
#!/usr/bin/ruby

# Module defined in trig.rb file

module Trig
   PI = 3.141592654
   def Trig.sin(x)
   # ..
   end
   def Trig.cos(x)
   # ..
   end
end

```

我们可以再定义一个具有相同函数名称但功能不同的模块 -

```
#!/usr/bin/ruby

# Module defined in moral.rb file

module Moral
   VERY_BAD = 0
   BAD = 1
   def Moral.sin(badness)
   # ...
   end
end

```

与类方法一样，每当您在模块中定义方法时，您都需要指定模块名称，后跟一个点，然后是方法名称。

## Ruby require 语句

require语句类似于C和C++的include语句以及Java的import语句。如果第三个程序想要使用任何定义的模块，它可以简单地使用 Ruby *require*语句加载模块文件 -

### 句法

```
require filename

```

此处，不需要提供**.rb**扩展名和文件名。

### 例子

```
$LOAD_PATH << '.'

require 'trig.rb'
require 'moral'

y = Trig.sin(Trig::PI/4)
wrongdoing = Moral.sin(Moral::VERY_BAD)

```

这里我们使用**$LOAD_PATH << '.'** 让 Ruby 知道必须在当前目录中搜索包含的文件。如果您不想使用 $LOAD_PATH，则可以使用**require_relative**来包含相对目录中的文件。

**重要**- 在这里，两个文件都包含相同的函数名称。因此，这将导致代码在调用程序中包含歧义，但模块避免了这种代码歧义，我们可以使用模块名称调用适当的函数。

## Ruby include 语句

您可以将模块嵌入到类中。要将模块嵌入到类中，您可以在类中使用*include语句 -*

### 句法

```
include modulename

```

如果模块是在单独的文件中定义的，则需要在将模块嵌入到类中之前使用*require语句包含该文件。*

### 例子

*考虑在support.rb*文件中编写的以下模块。

```
module Week
   FIRST_DAY = "Sunday"
   def Week.weeks_in_month
      puts "You have four weeks in a month"
   end
   def Week.weeks_in_year
      puts "You have 52 weeks in a year"
   end
end

```

现在，您可以将此模块包含在类中，如下所示 -

```
#!/usr/bin/ruby
$LOAD_PATH << '.'
require "support"

class Decade
include Week
   no_of_yrs = 10
   def no_of_months
      puts Week::FIRST_DAY
      number = 10*12
      puts number
   end
end
d1 = Decade.new
puts Week::FIRST_DAY
Week.weeks_in_month
Week.weeks_in_year
d1.no_of_months

```

这将产生以下结果 -

```
Sunday
You have four weeks in a month
You have 52 weeks in a year
Sunday
120

```

## Ruby 中的混入

在阅读本节之前，我们假设您了解面向对象的概念。

当一个类可以从多个父类继承特性时，该类就应该表现出多重继承。

Ruby 不直接支持多重继承，但 Ruby 模块还有另一个奇妙的用途。他们一下子就几乎消除了多重继承的需要，提供了一种称为*mixin*的工具。

Mixins 为您提供了一种向类添加功能的完美控制方式。然而，当 mixin 中的代码开始与使用它的类中的代码进行交互时，它们的真正威力就会显现出来。

让我们检查以下示例代码以了解 mixin -

```
module A
   def a1
   end
   def a2
   end
end
module B
   def b1
   end
   def b2
   end
end

class Sample
include A
include B
   def s1
   end
end

samp = Sample.new
samp.a1
samp.a2
samp.b1
samp.b2
samp.s1

```

模块A由方法a1和a2组成。模块B由方法b1和b2组成。Sample 类包含模块 A 和 B。 Sample 类可以访问所有四个方法，即 a1、a2、b1 和 b2。因此，您可以看到类 Sample 继承自这两个模块。因此，您可以说 Sample 类显示了多重继承或*mixin*。