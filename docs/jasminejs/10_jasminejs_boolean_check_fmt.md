# JasmineJS - 布尔检查

除了相等性检查之外，Jasmine 还提供了一些检查布尔条件的方法。以下是帮助我们检查布尔条件的方法。

## `toBeTruthy()`

Jasmine 中使用此布尔匹配器来检查结果是否等于 `true` 或 `false`。

下面的例子将帮助我们理解`toBeTruthy()`函数的工作原理。

### ExpectSpec.js

```javascript
describe("Different Methods of Expect Block",function () {
   it("The Example of toBeTruthy() method",function () {   
      expect(expectexam.exampleoftrueFalse(5)).toBeTruthy();    
   });
}); 
```

### Expectexam.js

```javascript
window.expectexam = {  
   exampleoftrueFalse: function (num) {  
      if(num < 10)    
         return true;  
      else   
         return false;  
   },  
};
```

当我们传递小于 10 的数字 5 时，该测试用例将通过并给出以下输出。

![真实方法](img/0fa518393593d94b9be93da9ee57b1b0.png)

如果我们传递一个大于 10 的数字，那么这个绿色测试将变为红色。在第二个屏幕截图中，您可以看到在传递一些大于 10 的值时，预期的测试用例失败并生成红色输出，指出“预期 false 为 true”。

![真实错误](img/fdf4e9acfbf920f7f432eda077418648.png)

## `toBeFalsy()`

`toBeFalsy()` 的工作方式也与 `toBeTruthy()` 方法相同。它将输出匹配为 `false`，而 `toBeTruthy` 将输出匹配为 `true`。下面的例子将帮助您理解`toBeFalsy()`的基本工作原理。

### ExpectSpec.js

```javascript
describe("Different Methods of Expect Block",function() { 
   it("The Example of toBeTruthy() method",function () {
      expect(expectexam.exampleoftrueFalse(15)).toBeFalsy();   
   });
});
```

### Expectexam.js

```javascript
window.expectexam = {  
   exampleoftrueFalse: function (num) {  
      if(num < 10)    
         Return true;  
      else   
         return false; 
   },
}; 
```

上面的代码将通过 Jasmine 测试用例，因为我们传递的值超过 10 并且预计输出为 `false`。因此，浏览器将向我们显示一个绿色标志，这意味着它已经通过。

![真实方法](img/0fa518393593d94b9be93da9ee57b1b0.png)