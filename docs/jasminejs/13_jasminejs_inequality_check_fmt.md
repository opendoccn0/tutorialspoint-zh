# JasmineJS - 不平等检查

到目前为止，我们已经讨论了 Jasmine 中的不同方法，这些方法可以帮助我们根据需求测试不同的场景。在本章中，我们将学习不同的匹配器，它们将帮助我们检查 JS 文件中的不等式条件。以下是用于此目的的匹配器。

## ToBeGreaterThan()

顾名思义，这个匹配器有助于检查大于条件。让我们使用以下代码修改`customerMatcher.js`。

```javascript
describe("Different Methods of Expect Block",function () { 
   var exp = 8;

   it("Example of  toBeGreaterThan()", function () {
      expect(exp).toBeGreaterThan(5);
   });
});
```

在上面的代码中，我们期望变量`exp`的值将大于5。现在由于变量`exp`的值是`8`，大于`5`，所以这段代码将生成绿色屏幕截图。

![大于方法](img/84dc2b8d26de3d376868993068e95232.png)

现在，让我们再次将变量的值修改为`4`，并使该测试失败。为此，我们需要使用以下代码修改`js文件`。

```javascript
describe("Different Methods of Expect Block",function () {  
   var exp = 4;

   it ("Example of toBeGreaterThan()", function () {
      expect(exp).toBeGreaterThan(5); 
   });
});
```

此代码将失败，因为值 4 不能大于 5。因此它将产生以下输出。

![大于错误](img/336d603499c57d5d4ff273e26216abdf.png)

## ToBe小于()

该匹配器有助于检查测试场景的小于条件。它的Behave与 `toBeGreaterThan()` 匹配器的Behave完全相反。现在让我们看看这个匹配器是如何工作的。让我们相应地修改`customerMatcher.js`文件。

```javascript
describe("Different Methodsof Expect Block",function () { 
   var exp = 4;

   it("Example of toBeLessThan()", function() { 
      expect(exp).toBeLessThan(5);    
   });
});
```

与前面的示例一样，我们有一个值为`4`的变量。在这段代码中，我们检查该变量的值是否小于 5。这段代码将生成以下输出。

![小于法](img/6729bb13aebe1f66b509c6b58c2b6cef.png)

现在为了让这个失败，我们需要为变量 `exp` 分配一些更大的数字。让我们这样做并测试该应用程序。我们将 25 作为`exp`的值，这肯定会抛出错误并产生以下红色屏幕截图。

![小于误差](img/45e8025c59db91fd60a67a22d6147ab2.png)