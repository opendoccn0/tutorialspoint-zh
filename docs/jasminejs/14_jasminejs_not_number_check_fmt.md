# JasmineJS - 不是数字检查

Jasmine 提供了一个特殊的匹配器来检查这种特殊类型的测试场景，即`toBeNaN()`。

让我们使用以下代码修改`customerMatcher.js`。

```javascript
describe("Different Methods of Expect Block",function () { 
   it("Example of toBeNaN()", function () { 
      expect(0 / 0).toBeNaN(); 
   });
});
```

这里我们要测试的是无法确定的“0/0”的值是多少。因此，这段代码将生成以下绿色屏幕截图。

![托贝南](img/2edf3b8e72d2cd3ba478d3b9fa4b9f50.png)

现在让我们再次使用以下逻辑修改代码，其中我们将一个变量`exp`分配给 25，并期望结果不是它除以 5 的数字 1。

```javascript
describe("Different Methods of Expect Block",function () { 
   var exp = 25;

   it("Example of toBeNaN()", function () { 
      expect(exp/5).toBeNaN(); 
   });
});
```

这段代码将产生以下输出。

![托贝南输出](img/4cc2395503d9027fe9e8adc37e59e9dd.png)