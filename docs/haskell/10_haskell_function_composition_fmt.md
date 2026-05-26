# Haskell - 函数组合

## 函数组合的定义与数学背景

函数组合是使用一个函数的输出作为另一个函数的输入的过程。如果我们学习其背后的数学原理，那就更好理解了。在数学中，复合用`f{g(x)}`表示，其中`g()`是一个函数，其输出用作另一个函数（即`f()`）的输入。

## 在 Haskell 中实现函数组合

函数组合可以使用任意两个函数来实现，只要一个函数的输出类型与第二个函数的输入类型匹配。我们在 Haskell 中使用点运算符 (`.`) 来实现函数组合。

## 示例：判断奇偶数

看一下下面的示例代码。在这里，我们使用函数组合来计算输入数字是偶数还是奇数。

[现场演示](http://tpcg.io/wI0uLg)

```haskell
eveno :: Int -> Bool 
noto  :: Bool -> String

eveno x = if x `rem` 2 == 0 
   then True 
else False 
noto x = if x == True 
   then "This is an even Number" 
else "This is an ODD number"

main = do 
   putStrLn "Example of Haskell Function composition" 
   print ((noto.eveno)(16))
```

在这里，在`main`函数中，我们同时调用两个函数`noto`和`eveno`。编译器将首先以`16`作为参数调用函数`eveno()`。此后，编译器将使用`eveno`方法的输出作为`noto()`方法的输入。

其输出如下：

```
Example of Haskell Function composition                
"This is an even Number"
```

由于我们提供数字 16 作为输入（这是一个偶数），`eveno()`函数返回`True`，它成为`noto()`函数的输入并返回输出：“This is an even Number”。