# JasmineJS - 空检查

Jasmine 提供了多种不同的方法来检查实际输出是否为 Null、已定义或未定义。在本章中，我们将学习如何实现不同的 Jasmine 方法来检查上述场景。

## `toBeDefined()`

该匹配器用于检查代码中的任何变量是否是预定义的。让我们根据此示例修改`customerMatcherSpec.js`文件。

```javascript
currentVal = 0;

describe("Different Methods  of Expect Block",function () { 
   it("Example of  toBeDefined", function () {
      expect(currentVal).toBeDefined();
   });
});
```

在上面的代码中，`toBeDefined()`将检查变量`currentVal`是否在系统中定义。由于`currentVal`在开始时被定义为 0，因此该测试将通过并生成绿色屏幕截图作为输出。

![待定义方法](img/8772e1f34747ace34cefaefc3e021a86.png)

再次在上面的示例中，让我们删除实际上定义“currentVal”的第一行并再次运行。然后我们将看到一个红色屏幕，这意味着测试实际上失败了，因为我们期望定义一个未定义的值。以下屏幕截图将是输出文件。

![待定义错误](img/8be31cad3804bdef725f63c77ce084bb.png)

## `toBeUndefined()`

这个匹配器有助于检查任何变量之前是否未定义，基本上它的工作原理与之前的匹配器`toBeDefined`相反。在下面的示例中，我们将学习如何使用这个匹配器。让我们使用以下条目修改我们的 Spec 文件，即`customerMatcher.js`文件。

```javascript
describe("Different Methods of Expect Block",function () { 
   it("Example of toBeUndefine()", function () { 
      var undefineValue; 
      expect(undefineValue).toBeUndefined(); 
   });
});
```

在上一节中，我们将验证变量`undefineValue`是否实际上未定义。将此文件添加到 SpecRunner 后，我们将收到一个绿色屏幕截图作为输出，这告诉我们该值实际上之前并未定义。

![toBeUndefine 方法](img/784ee98c56c686257d253e0c0040f453.png)

再次让我们用一些预定义值定义变量，看看它是否会抛出错误。新的`customerMatcher.js`如下所示。

```javascript
describe("Different Methods of Expect Block",function () {
   it("Example oftoBeUndefine()", function () { 
      var undefineValue = 0;
      expect(undefineValue).toBeUndefined();
   });
});
```

上面的代码会抛出错误并生成红色屏幕截图，因为我们已经将`undefineValue`值定义为`0`并期望它未被定义。运行`SpecRunner.html`文件时将生成以下屏幕截图。

![toBeUndefine 错误](img/89b871e3206f4e6e50c9178e7379ecdb.png)

## `toBeNull()`

正如名称所示，该匹配器有助于检查空值。让我们使用以下代码再次修改`customerMatcherSpec.js`文件。

```javascript
describe("Different Methods of Expect Block",function () { 
   var value = null;

   it("Example of toBeNull()", function () { 
      expect(value).toBeNull();
   });
});
```

在上面的代码中，我们提到了一个变量`value`，并且我们明确将该值指定为 null。在 expect 块中，`toBeNull()`匹配器将检查这个值并给出相应的结果。以下是上述代码在 SpecRunner.html 文件的帮助下运行时的输出。

![为空方法](img/e03a7b1cbacba7822c6e54f377aef01a.png)

现在让我们通过提供除 null 之外的一些定义值来进行测试。请相应修改`customerMatcher.js`文件。

```javascript
describe("Different Methods of Expect Block",function () {
   var value = "TutorialsPoint";

   it("Example of  toBeNull()", function () { 
      expect(value).toBeNull();
   });
});
```

在上面的例子中，我们用“TutorialsPoint”修改了变量值，它不是空值。因此，此测试将失败并生成红色屏幕截图作为输出。

![为空错误](img/e9d796889c049948c4e82faa7ed6ef99.png)