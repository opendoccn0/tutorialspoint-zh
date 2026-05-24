# Perl - 参考资料

* * *

Perl 引用是一种标量数据类型，它保存另一个值的位置，该值可以是标量、数组或散列。由于其标量性质，可以在任何地方使用引用，也可以使用标量。

您可以构造包含对其他列表的引用的列表，这些列表可以包含对哈希的引用，等等。这就是 Perl 中嵌套数据结构的构建方式。

## 创建参考文献

通过在任何变量、子例程或值前面添加反斜杠前缀，可以轻松地为任何变量、子例程或值创建引用，如下所示 -

```
$scalarref = \$foo;
$arrayref  = \@ARGV;
$hashref   = \%ENV;
$coderef   = \&handler;
$globref   = \*foo;

```

您无法使用反斜杠运算符在 I/O 句柄（文件句柄或 dirhandle）上创建引用，但可以使用方括号创建对匿名数组的引用，如下所示 -

```
 $arrayref = [1, 2, ['a', 'b', 'c']];

```

类似地，您可以使用大括号创建对匿名哈希的引用，如下所示 -

```
$hashref = {
   'Adam'  => 'Eve',
   'Clyde' => 'Bonnie',
};

```

可以使用不带子名的 sub 创建对匿名子例程的引用，如下所示 -

```
$coderef = sub { print "Boink!\n" };

```

## 解引用

取消引用将值从参考点返回到该位置。要取消引用引用，只需使用 $、@ 或 % 作为引用变量的前缀，具体取决于引用是指向标量、数组还是散列。以下是解释该概念的示例 -

[*现场演示*](http://tpcg.io/CvgiO6) *```
#!/usr/bin/perl

$var = 10;

# Now $r has reference to $var scalar.
$r = \$var;

# Print value available at the location stored in $r.
print "Value of $var is : ", $$r, "\n";

@var = (1, 2, 3);
# Now $r has reference to @var array.
$r = \@var;
# Print values available at the location stored in $r.
print "Value of @var is : ",  @$r, "\n";

%var = ('key1' => 10, 'key2' => 20);
# Now $r has reference to %var hash.
$r = \%var;
# Print values available at the location stored in $r.
print "Value of %var is : ", %$r, "\n";

```

当执行上面的程序时，它会产生以下结果 -

```
Value of 10 is : 10
Value of 1 2 3 is : 123
Value of %var is : key220key110

```

如果您不确定变量类型，那么可以使用**ref**轻松了解其类型，如果其参数是引用，则返回以下字符串之一。否则，它返回 false -

```
SCALAR
ARRAY
HASH
CODE
GLOB
REF

```

让我们尝试以下示例 -

[*现场演示*](http://tpcg.io/r8gNdB) *```
#!/usr/bin/perl

$var = 10;
$r = \$var;
print "Reference type in r : ", ref($r), "\n";

@var = (1, 2, 3);
$r = \@var;
print "Reference type in r : ", ref($r), "\n";

%var = ('key1' => 10, 'key2' => 20);
$r = \%var;
print "Reference type in r : ", ref($r), "\n";

```

当执行上面的程序时，它会产生以下结果 -

```
Reference type in r : SCALAR
Reference type in r : ARRAY
Reference type in r : HASH

```

## 循环引用

当两个引用包含对彼此的引用时，就会发生循环引用。创建引用时必须小心，否则循环引用可能会导致内存泄漏。以下是一个例子 -

[*现场演示*](http://tpcg.io/6NQj9Y) *```
#!/usr/bin/perl

 my $foo = 100;
 $foo = \$foo;

 print "Value of foo is : ", $$foo, "\n";

```

当执行上面的程序时，它会产生以下结果 -

```
Value of foo is : REF(0x9aae38)

```

## 对函数的引用

如果您需要创建一个信号处理程序，以便可以通过在函数名称前添加 \& 来生成对函数的引用，并且要取消引用该引用，您只需使用与符号 & 在引用变量前面添加前缀，则可能会发生这种情况。以下是一个例子 -

[*现场演示*](http://tpcg.io/m2XPwu) *```
#!/usr/bin/perl

# Function definition
sub PrintHash {
   my (%hash) = @_;

   foreach $item (%hash) {
      print "Item : $item\n";
   }
}
%hash = ('name' => 'Tom', 'age' => 19);

# Create a reference to above function.
$cref = \&PrintHash;

# Function call using reference.
&$cref(%hash);

```

当执行上面的程序时，它会产生以下结果 -

```
Item : name
Item : Tom
Item : age
Item : 19

```****