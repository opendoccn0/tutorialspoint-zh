# JasmineJS - 异常检查

除了不同的计算匹配器之外，Jasmine 还提供了一些有用的匹配器来检查程序的异常。让我们使用以下代码集修改 JavaScript。

```javascript
var throwMeAnError = function() {   
   throw new Error(); 
};

describe("Different Methods of Expect Block", function() {  
   var exp = 25;

   it ("Hey this will throw an Error ", function() { 
      expect(throwMeAnError).toThrow(); 
   }); 
});
```

在上面的示例中，我们创建了一个方法，该方法故意从该方法引发异常，并且在 `Expect` 块中我们期望捕获错误。如果一切顺利，那么这段代码将产生以下输出。

![异常块](img/66d19fcc3bc5c519a0f29924afa816d9.png)

现在，为了让这个测试用例失败，我们需要省略函数`throwMeAnError`中的 `throw` 语句。以下代码将生成红色屏幕截图作为输出，因为该代码不满足我们的要求。

```javascript
var throwMeAnError = function() {   
   //throw new Error(); 
};

describe("Different Methods of Expect Block",function() {  
   var exp = 25;

   it("Hey this will throw an Error ", function() {  
      expect(throwMeAnError).toThrow();    
   }); 
});
```

可以看出，我们已经对方法抛出异常的那一行进行了注释。以下是成功执行 `SpecRunner.html` 时上述代码的输出。

![异常错误](img/3bdbcb36ab58d6915b6fceeeac6b0984.png)

## 茉莉花.Any()

`Any` 是当我们不确定输出时使用的特殊匹配器。在下面的示例中，我们将了解其工作原理。让我们使用以下代码修改 `customerMatcher.js`。

```javascript
var addAny = function() {
   var sum = this.currentVal;

   for (var i = 0; i < arguments.length; i++) { 
      sum += arguments[i]; 
   }

   this.currentVal = sum;  
   return this.currentVal; 
}

describe("Different Methods of Expect Block",function () {

   it("Example of any()", function() { 
      expect(addAny(9,9)).toEqual(jasmine.any(Number)); 
   });
});
```

在这里，我们声明了一个函数，它将为我们提供作为参数提供的数字的总和。在 `expect` 块中，我们期望结果可以是任何东西，但它应该是一个数字。

由于总和后的 9 和 9 都为 18，因此该测试将通过，并将生成以下绿色屏幕截图作为输出。

![任何方法](img/b10143b1a40d51ed7555091afb2969dc.png)

现在让我们根据以下代码更改代码，其中我们期望字符串类型变量作为函数 `addAny()` 的输出。

```javascript
var addAny = function() { 
   var sum = this.currentVal;

   for(var i = 0; i < arguments.length; i++) { 
      sum += arguments[i]; 
   }

   this.currentVal = sum; 
   return this.currentVal; 
}

describe("Different Methodsof Expect Block",function () { 
   it("Example of any()", function () { 
      expect(addAny(9,9)).toEqual(jasmine.any(String));    
   });
});
```

以下是上述代码的输出。

![任何错误](img/499bf2bcd636d8fd324c8fd44ea1cf8e.png)