# Atomics - isLockFree() 方法

* * *

**isLockFree**方法用于确定Atomics操作是否使用锁。如果给定大小是整数 TypedArray 类型的 TypedArray.BYTES_PER_ELEMENT 属性之一，则返回 true。TypedArray.BYTES_PER_ELEMENT 表示类型化数组的每个元素的大小（以字节为单位）。

## 句法

```
Atomics.isLockFree(size)

```

### 参数

*   **要检查的**大小（以字节为单位）。****

 **### 返回

如果操作是无锁的，则返回 true，否则返回 false。

## 例子

以下是实现 JavaScript Atomics 的代码 -

[*现场演示*](http://tpcg.io/sOXYDTXb) *```
<!DOCTYPE html>
<html lang="en">
   <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Atomics Example</title>
      <style>
         .result {
            font-size: 20px;
            border: 1px solid black;
         }
      </style>
   </head>
   <body onLoad="operate();">
      <h1>JavaScript Atomics Properties</h1>
      <div class="result"></div>
      <p>Atomics.isLockFree(1)</p>
      <p>Atomics.isLockFree(3)</p>
      <script>
         function operate(){
            let container = document.querySelector(".result");
            // create a SharedArrayBuffer
            var buffer = new SharedArrayBuffer(25);
            var arr = new Uint8Array(buffer);
            // Initialise element at zeroth position of array with 6
            arr[0] = 6;
            // Int8Array.BYTES_PER_ELEMENT = 1
            container.innerHTML = Atomics.isLockFree(Int8Array.BYTES_PER_ELEMENT) + '<br/>' + Atomics.isLockFree(3);
         }
      </script>
   </body>
</html>

```

## 输出

验证结果。

[/atomics/src/atomics_islockfree.htm](/atomics/src/atomics_islockfree.htm)***