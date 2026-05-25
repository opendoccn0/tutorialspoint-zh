# QUnit - 期望断言

* * *

我们可以使用**assert.expect()**函数来检查测试中断言的数量。在下面的示例中，我们期望在测试中做出三个断言。

[*现场演示*](http://tpcg.io/Mssrym) *```
<html>
   <head>
      <meta charset = "utf-8">
      <title>QUnit basic example</title>
      <link rel = "stylesheet" href = "https://code.jquery.com/qunit/qunit-1.22.0.css">
      <script src = "https://code.jquery.com/qunit/qunit-1.22.0.js"></script>
   </head>

   <body>
      <div id = "qunit"></div>
      <div id = "qunit-fixture"></div> 
      <script>
         QUnit.test( "multiple call test()", function( assert ) {
            assert.expect( 3 );
            var done = assert.async( 3 );

            setTimeout(function() {
               assert.ok( true, "first callback." );
               done();
            }, 500 );

            setTimeout(function() {
               assert.ok( true, "second callback." );
               done();
            }, 500 );

            setTimeout(function() {
               assert.ok( true, "third callback." );
               done();
            }, 500 );
         });		 
      </script>
   </body>
</html>

```

## 验证输出

您应该看到以下结果 -

[/qunit/src/expect_assertions.htm](/qunit/src/expect_assertions.htm)*