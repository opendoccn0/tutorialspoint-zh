# QUnit - 仅测试

* * *

有时，我们的代码尚未准备好，并且为测试该方法/代码而编写的测试用例（如果运行）会失败。**QUnit.only**在这方面有帮助。仅使用方法编写的测试方法将被执行，而其他测试将不会运行。如果指定了多个 only 方法，则仅执行第一个方法。让我们只看看实际操作的方法。

[*现场演示*](http://tpcg.io/wjyjG0) *```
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
         QUnit.module( "Module A", {
            beforeEach: function( assert ) {
               assert.ok( true, "before test case" );
            }, afterEach: function( assert ) {
               assert.ok( true, "after test case" );
            }
         });

         QUnit.test( "test case 1", function( assert ) {
            assert.ok( true, "Module A: in test case 1" );
         });

         QUnit.only( "test case 2", function( assert ) {
            assert.ok( true, "Module A: in test case 2" );
         });

         QUnit.test( "test case 3", function( assert ) {
            assert.ok( true, "Module A: in test case 3" );
         });

         QUnit.test( "test case 4", function( assert ) {
            assert.ok( true, "Module A: in test case 4" );
         });	 
      </script>
   </body>
</html>

```

## 验证输出

您应该看到以下结果 -

[/qunit/src/only_test.htm](/qunit/src/only_test.htm)*