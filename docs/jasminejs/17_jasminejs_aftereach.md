# JasmineJS - afterEach()

* * *

与 beforeEach() 一样，afterEach() 的工作方式完全相同。它在执行spec块之后执行。让我们使用以下代码修改前面的示例。

```
var currentVal = 0; 

afterEach(function() { 
   currentVal = 5;  
});  

describe("Different Methods of Expect Block",function() { 
   it("first call ", function() { 
      expect(currentVal).toEqual(0);     
   });     

   it("second call ",  function() { 
      expect(currentVal).toEqual(5);     
   });
});

```

在上面的例子中，在运行第一个spec块时，currentVal的值为**0。**因此，它将通过测试用例，但在运行第一个it块之后，Jasmine编译运行了afterEach()块，这使得currentVal 为 5。因此它也满足第二种情况并产生绿色屏幕截图作为输出。

![每个之后](img/98cbab8148e964d8a3fd28a5a8eb01a2.png)