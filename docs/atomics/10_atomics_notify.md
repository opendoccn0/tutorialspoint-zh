# Atomics - notify() 方法

* * *

**notify**方法通知等待的代理唤醒。通知方法仅适用于使用 SharedArrayBuffer 创建的 Int32Array。如果使用非共享 ArrayBuffer 对象，则返回 0。

## 句法

```
Atomics.notify(typedArray, index, count)

```

### 参数

*   **typedArray**是一个共享的 Int32Array。

*   **索引**是类型数组中要唤醒的位置。

*   **count**是要通知的Hibernate代理的数量。

### 返回

返回被唤醒的代理数量。

### 例外情况

*   **如果传递的数组不是整数类型数组，则会出现**TypeError 。****

***   **如果传递的索引在类型化数组中超出范围，则出现**RangeError 。****** 

 ****## 例子

以下是实现 JavaScript Atomics 的代码 -

[*现场演示*](http://tpcg.io/ZSSXAVX0) *```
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
      <p>Atomics.store(arr, 0, 5)</p>
      <p>Atomics.notify(arr, 0, 1)</p>
      <script>
         function operate(){
            let container = document.querySelector(".result");
            // create a SharedArrayBuffer
            var buffer = new SharedArrayBuffer(16);
            var arr = new Int32Array(buffer);
            // Initialise element at zeroth position of array with 6
            arr[0] = 6;            
            container.innerHTML = Atomics.store(arr, 0, 5) + '<br>' + Atomics.notify(arr, 0, 1);
         }
      </script>
   </body>
</html>

```

## 输出

验证结果。

[/atomics/src/atomics_notify.htm](/atomics/src/atomics_notify.htm)*****