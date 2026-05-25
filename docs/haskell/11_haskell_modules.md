# Haskell - 模块

* * *

如果您使用过 Java，那么您就会知道所有类是如何绑定到名为**package**的文件夹中的。**同样，Haskell 可以被认为是模块**的集合。

Haskell 是一种函数式语言，所有内容都表示为表达式，因此模块可以被称为相似或相关类型函数的集合。

您可以**将**一个函数从一个模块导入到另一个模块中。在开始定义其他函数之前，所有“导入”语句都应该首先出现。在本章中，我们将学习 Haskell 模块的不同功能。

## 列表模块

**List**提供了一些很棒的函数来处理**列表**类型数据。导入 List 模块后，您就可以使用多种功能。

在下面的示例中，我们使用了 List 模块下的一些重要函数。

[*现场演示*](http://tpcg.io/WEPxZ1) *```
import Data.List  

main = do  
   putStrLn("Different methods of List Module") 
   print(intersperse '.' "Tutorialspoint.com") 
   print(intercalate " " ["Lets","Start","with","Haskell"]) 
   print(splitAt 7 "HaskellTutorial") 
   print (sort [8,5,3,2,1,6,4,2])

```

在这里，我们有很多函数，甚至没有定义它们。这是因为这些函数在 List 模块中可用。导入 List 模块后，Haskell 编译器使所有这些函数在全局命名空间中可用。因此，我们可以使用这些函数。

我们的代码将产生以下输出 -

```
Different methods of List Module
"T.u.t.o.r.i.a.l.s.p.o.i.n.t...c.o.m"
"Lets Start with Haskell"
("Haskell","Tutorial")
[1,2,2,3,4,5,6,8]

```

## 字符模块

**Char**模块有大量预定义函数可用于处理字符类型。看一下下面的代码块 -

[*现场演示*](http://tpcg.io/gsPDQu) *```
import Data.Char 

main = do  
   putStrLn("Different methods of Char Module") 
   print(toUpper 'a') 
   print(words "Let us study tonight") 
   print(toLower 'A')

```

此处，函数**toUpper**和**toLower**已在**Char**模块内定义。它将产生以下输出 -

```
Different methods of Char Module
'A'
["Let","us","study","tonight"]
'a'

```

## 地图模块

**Map**是一种未排序的增值pair型数据类型。它是一个广泛使用的模块，具有许多有用的功能。以下示例显示如何使用地图模块中提供的预定义函数。

[*现场演示*](http://tpcg.io/MaJ8YM) *```
import Data.Map (Map) 
import qualified Data.Map as Map  --required for GHCI  

myMap :: Integer -> Map Integer [Integer] 
myMap n = Map.fromList (map makePair [1..n]) 
   where makePair x = (x, [x])  

main = print(myMap 3)

```

它将产生以下输出 -

```
fromList [(1,[1]),(2,[2]),(3,[3])] 

```

## 设置模块

Set 模块有一些非常有用的预定义函数来操作数学数据。集合被实现为二叉树，因此集合中的所有元素必须是唯一的。

看看下面的示例代码

[*现场演示*](http://tpcg.io/BLOPXh) *```
import qualified Data.Set as Set   

text1 = "Hey buddy"   
text2 = "This tutorial is for Haskell"   

main = do  
   let set1 = Set.fromList text1   
       set2 = Set.fromList text2 
   print(set1) 
   print(set2)    

```

在这里，我们将字符串修改为集合。它将产生以下输出。观察输出集没有重复字符。

```
fromList " Hbdeuy"
fromList " HTaefhiklorstu"

```

## 定制模块

让我们看看如何创建一个可以在其他程序中调用的自定义模块。为了实现这个自定义模块，我们将创建一个名为**“custom.hs”**的单独文件以及**“main.hs”**。

让我们创建自定义模块并在其中定义一些函数。

### 定制.hs

```
module Custom ( 
   showEven, 
   showBoolean 
) where 

showEven:: Int-> Bool 
showEven x = do 

if x 'rem' 2 == 0 
   then True 
else False 
showBoolean :: Bool->Int 
showBoolean c = do 

if c == True 
   then 1 
else 0 

```

我们的自定义模块已准备就绪。现在，让我们将其导入到程序中。

### 主要.hs

```
import Custom 

main = do 
   print(showEven 4) 
   print(showBoolean True) 

```

我们的代码将生成以下输出 -

```
True
1

```

showEven函数返回**True ，因为****“** 4”是偶数。showBool **​​ean**函数返回“1”，因为我们传递给该函数的布尔函数是“True”。****