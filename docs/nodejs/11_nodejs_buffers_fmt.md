# Node.js - 缓冲区

纯 JavaScript 对 Unicode 是友好的，但对于二进制数据则不然。在处理 TCP 流或文件系统时，有必要处理八位字节流。Node 提供 `Buffer` 类，该类提供实例来存储类似于整数数组的原始数据，但对应于 V8 堆外部的原始内存分配。

`Buffer` 类是一个全局类，可以在应用程序中访问而无需导入 `buffer` 模块。

## 创建缓冲区

节点缓冲区可以通过多种方式构建。

### 方法一

以下是创建 10 个八位字节的未初始化缓冲区的语法：

```javascript
var buf = new Buffer(10);
```

### 方法二

以下是从给定数组创建缓冲区的语法：

```javascript
var buf = new Buffer([10, 20, 30, 40, 50]);
```

### 方法三

以下是从给定字符串和可选编码类型创建缓冲区的语法：

```javascript
var buf = new Buffer("Simply Easy Learning", "utf-8");
```

虽然 `utf8` 是默认编码，但您可以使用以下任何编码 `ascii`、`utf8`、`utf16le`、`ucs2`、`base64` 或 `hex`。

## 写入缓冲区

### 句法

以下是写入节点缓冲区的方法的语法：

```javascript
buf.write(string[, offset][, length][, encoding])
```

### 参数

这是所使用参数的描述：

*   `string` -- 这是要写入缓冲区的字符串数据。
*   `offset` -- 这是开始写入的缓冲区的索引。默认值为 0。
*   `length` - 这是要写入的字节数。默认为 `buffer.length`。
*   `encoding` - 使用的编码。`utf8` 是默认编码。

### 返回值

此方法返回写入的八位字节数。如果缓冲区中没有足够的空间来容纳整个字符串，它将写入字符串的一部分。

### 例子

[现场演示](http://tpcg.io/alIhez)

```javascript
buf = new Buffer(256);
len = buf.write("Simply Easy Learning");

console.log("Octets written : "+  len);
```

执行上述程序时，会产生以下结果：

```
Octets written : 20
```

## 从缓冲区读取

### 句法

以下是从节点缓冲区读取数据的方法的语法：

```javascript
buf.toString([encoding][, start][, end])
```

### 参数

这是所使用参数的描述：

*   `encoding` - 使用的编码。`utf8` 是默认编码。
*   `start` - 开始读取的开始索引，默认为 0。
*   `end` - 结束读取的结束索引，默认为完整缓冲区。

### 返回值

此方法从使用指定字符集编码编码的缓冲区数据中解码并返回字符串。

### 例子

[现场演示](http://tpcg.io/ozPB1q)

```javascript
buf = new Buffer(26);
for (var i = 0 ; i < 26 ; i++) {
  buf[i] = i + 97;
}

console.log( buf.toString('ascii'));       // outputs: abcdefghijklmnopqrstuvwxyz
console.log( buf.toString('ascii',0,5));   // outputs: abcde
console.log( buf.toString('utf8',0,5));    // outputs: abcde
console.log( buf.toString(undefined,0,5)); // encoding defaults to 'utf8', outputs abcde
```

执行上述程序时，会产生以下结果：

```
abcdefghijklmnopqrstuvwxyz
abcde
abcde
abcde
```

## 将缓冲区转换为 JSON

### 句法

以下是将 Node Buffer 转换为 JSON 对象的方法的语法：

```javascript
buf.toJSON()
```

### 返回值

此方法返回 `Buffer` 实例的 JSON 表示形式。

### 例子

[现场演示](http://tpcg.io/HKLyQH)

```javascript
var buf = new Buffer('Simply Easy Learning');
var json = buf.toJSON(buf);

console.log(json);
```

执行上述程序时，会产生以下结果：

```
{ type: 'Buffer',
   data: 
   [ 
      83,
      105,
      109,
      112,
      108,
      121,
      32,
      69,
      97,
      115,
      121,
      32,
      76,
      101,
      97,
      114,
      110,
      105,
      110,
   ]
}
```

## 连接缓冲区

### 句法

以下是将节点缓冲区连接到单个节点缓冲区的方法的语法：

```javascript
Buffer.concat(list[, totalLength])
```

### 参数

这是所使用参数的描述：

*   `list` - 要连接的 `Buffer` 对象的数组列表。
*   `totalLength` - 这是连接时缓冲区的总长度。

### 返回值

该方法返回一个 `Buffer` 实例。

### 例子

[现场演示](http://tpcg.io/3S6MKc)

```javascript
var buffer1 = new Buffer('TutorialsPoint ');
var buffer2 = new Buffer('Simply Easy Learning');
var buffer3 = Buffer.concat([buffer1,buffer2]);

console.log("buffer3 content: " + buffer3.toString());
```

执行上述程序时，会产生以下结果：

```
buffer3 content: TutorialsPoint Simply Easy Learning
```

## 比较缓冲区

### 句法

以下是比较两个节点缓冲区的方法的语法：

```javascript
buf.compare(otherBuffer);
```

### 参数

这是所使用参数的描述：

*   `otherBuffer` - 这是将与 `buf` 进行比较的另一个缓冲区。

### 返回值

返回一个数字，指示它是在排序顺序中位于 `otherBuffer` 之前还是之后，或者与 `otherBuffer` 相同。

### 例子

[现场演示](http://tpcg.io/HK7NxY)

```javascript
var buffer1 = new Buffer('ABC');
var buffer2 = new Buffer('ABCD');
var result = buffer1.compare(buffer2);

if(result < 0) {
   console.log(buffer1 +" comes before " + buffer2);
} else if(result === 0) {
   console.log(buffer1 +" is same as " + buffer2);
} else {
   console.log(buffer1 +" comes after " + buffer2);
}
```

执行上述程序时，会产生以下结果：

```
ABC comes before ABCD
```

## 复制缓冲区

### 句法

以下是复制节点缓冲区的方法的语法：

```javascript
buf.copy(targetBuffer[, targetStart][, sourceStart][, sourceEnd])
```

### 参数

这是所使用参数的描述：

*   `targetBuffer` - 将复制缓冲区的缓冲区对象。
*   `targetStart` - 数字，可选，默认值：0
*   `sourceStart` - 数字，可选，默认值：0
*   `sourceEnd` - 数字，可选，默认：`buffer.length`

### 返回值

无返回值。即使目标内存区域与源内存区域重叠，也会将数据从此缓冲区的区域复制到目标缓冲区中的区域。如果未定义，则 `targetStart` 和 `sourceStart` 参数默认为 0，而 `sourceEnd` 默认为 `buffer.length`。

### 例子

[现场演示](http://tpcg.io/55FELQ)

```javascript
var buffer1 = new Buffer('ABC');

//copy a buffer
var buffer2 = new Buffer(3);
buffer1.copy(buffer2);
console.log("buffer2 content: " + buffer2.toString());
```

执行上述程序时，会产生以下结果：

```
buffer2 content: ABC
```

## 切片缓冲区

### 句法

以下是获取节点缓冲区的子缓冲区的方法的语法：

```javascript
buf.slice([start][, end])
```

### 参数

这是所使用参数的描述：

*   `start` - 数字，可选，默认：0
*   `end` - 数字，可选，默认：`buffer.length`

### 返回值

返回一个新缓冲区，该缓冲区引用与旧缓冲区相同的内存，但通过开始（默认为 0）和结束（默认为 `buffer.length`）索引进行偏移和裁剪。负索引从缓冲区末尾开始。

### 例子

[现场演示](http://tpcg.io/iAMn0h)

```javascript
var buffer1 = new Buffer('TutorialsPoint');

//slicing a buffer
var buffer2 = buffer1.slice(0,9);
console.log("buffer2 content: " + buffer2.toString());
```

执行上述程序时，会产生以下结果：

```
buffer2 content: Tutorials
```

## 缓冲区长度

### 句法

以下是获取节点缓冲区大小（以字节为单位）的方法的语法：

```javascript
buf.length;
```

### 返回值

返回缓冲区的大小（以字节为单位）。

### 例子

[现场演示](http://tpcg.io/hp7qEE)

```javascript
var buffer = new Buffer('TutorialsPoint');

//length of the buffer
console.log("buffer length: " + buffer.length);
```

当执行上述程序时，它会产生以下结果：

```
buffer length: 14
```

## 方法参考

## 类方法

`new Buffer(大小)` 分配大小为八位字节的新缓冲区。请注意，大小不得超过 `kMaxLength`。否则，这里会抛出 `RangeError` 。

`new Buffer(缓冲区)` 将传递的缓冲区数据复制到新的 `Buffer` 实例中。

`new Buffer(str[, 编码])` 分配一个包含给定 `str` 的新缓冲区。编码默认为 `"utf8"`。

`buffer.length` 返回缓冲区的大小（以字节为单位）。请注意，这不一定是内容的大小。`length` 指的是为缓冲区对象分配的内存量。当缓冲区的内容改变时，它不会改变。

`buf.write(字符串[, 偏移量][, 长度][, 编码])` 将字符串写入缓冲区，使用给定的编码，从偏移量处开始写入。`offset` 默认为 0，`encoding` 默认为 `'utf8'`。`length` 是要写入的字节数。返回写入的八位字节数。

`buf.writeUIntLE(value, offset, byteLength[, noAssert])` 将值写入缓冲区的指定偏移量和字节长度处。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。默认为 `false`。

`buf.writeUIntBE(value, offset, byteLength[, noAssert])` 将值写入缓冲区的指定偏移量和字节长度处。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。默认为 `false`。

`buf.writeIntLE(value, offset, byteLength[, noAssert])` 将值写入缓冲区的指定偏移量和字节长度处。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。默认为 `false`。

`buf.writeIntBE(value, offset, byteLength[, noAssert])` 将值写入缓冲区的指定偏移量和字节长度处。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。默认为 `false`。

`buf.readUIntLE(offset, byteLength[, noAssert])` 所有数值读取方法的通用版本。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readUIntBE(offset, byteLength[, noAssert])` 所有数值读取方法的通用版本。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readIntLE(offset, byteLength[, noAssert])` 所有数值读取方法的通用版本。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readIntBE(offset, byteLength[, noAssert])` 所有数值读取方法的通用版本。支持高达 48 位的精度。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.toString([encoding][, start][, end])` 解码并返回使用指定字符集编码从缓冲区数据生成的字符串。

`buf.toJSON()` 返回 `Buffer` 实例的 JSON 表示。当对 `Buffer` 实例进行字符串化时，`JSON.stringify` 会隐式调用此函数。

`buf[index]` 获取并设置索引处的八位字节。这些值引用单个字节，因此合法范围在 0x00 到 0xFF 十六进制或 0 到 255 之间。

`buf.equals(otherBuffer)` 返回一个布尔值，指示此缓冲区与 `otherBuffer` 是否具有相同的字节。

`buf.compare(otherBuffer)` 返回一个数字，指示此缓冲区在排序顺序中是位于 `otherBuffer` 之前、之后还是相同。

`buf.copy(targetBuffer[, targetStart][, sourceStart][, sourceEnd])` 将数据从此缓冲区的一个区域复制到目标缓冲区的一个区域，即使目标内存区域与源区域重叠。如果未定义，`targetStart` 和 `sourceStart` 参数默认为 0，而 `sourceEnd` 默认为 `buffer.length`。

`buf.slice([start][, end])` 返回一个新的缓冲区，它引用与旧缓冲区相同的内存，但由起始（默认为 0）和结束（默认为 `buffer.length`）索引进行偏移和裁剪。负索引从缓冲区的末尾开始。

`buf.readUInt8(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个无符号 8 位整数。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readUInt16LE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个无符号 16 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readUInt16BE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个无符号 16 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readUInt32LE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个无符号 32 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readUInt32BE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个无符号 32 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readInt8(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个有符号 8 位整数。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readInt16LE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个有符号 16 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readInt16BE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个有符号 16 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readInt32LE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个有符号 32 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readInt32BE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个有符号 32 位整数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readFloatLE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个 32 位浮点数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readFloatBE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个 32 位浮点数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readDoubleLE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个 64 位双精度数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.readDoubleBE(offset[, noAssert])` 从缓冲区的指定偏移量处读取一个 64 位双精度数，使用指定的字节顺序格式。将 `noAssert` 设置为 `true` 可跳过对 `offset` 的验证。这意味着 `offset` 可能超出缓冲区的末尾。默认为 `false`。

`buf.writeUInt8(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处。请注意，该值必须是有效的无符号 8 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeUInt16LE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的无符号 16 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeUInt16BE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的无符号 16 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeUInt32LE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的无符号 32 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeUInt32BE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的无符号 32 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeInt8(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的有符号 8 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeInt16LE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的有符号 16 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeInt16BE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的有符号 16 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeInt32LE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的有符号 32 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeInt32BE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的有符号 32 位整数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeFloatLE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，该值必须是有效的 32 位浮点数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeFloatBE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，`value` 必须是有效的 32 位浮点数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeDoubleLE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，`value` 必须是有效的 64 位双精度数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.writeDoubleBE(value, offset[, noAssert])` 将值写入缓冲区的指定偏移量处，使用指定的字节顺序格式。请注意，`value` 必须是有效的 64 位双精度数。将 `noAssert` 设置为 `true` 可跳过对 `value` 和 `offset` 的验证。这意味着该值可能对于特定函数来说太大，并且 `offset` 可能超出缓冲区的末尾，导致值被静默丢弃。除非您确定其正确性，否则不应使用它。默认为 `false`。

`buf.fill(value[, offset][, end])` 用指定的值填充缓冲区。如果未给出 `offset`（默认为 0）和 `end`（默认为 `buffer.length`），它将填充整个缓冲区。

`Buffer.isEncoding(编码)` 如果编码是有效的编码参数，则返回 true，否则返回 false。

`Buffer.isBuffer(obj)` 测试 `obj` 是否是缓冲区。

`Buffer.byteLength(字符串[,编码])` 给出字符串的实际字节长度。编码默认为“utf8”。它与 `String.prototype.length` 不同，因为 `String.prototype.length` 返回字符串中的字符数。

`Buffer.concat(列表[, 总长度])` 返回一个缓冲区，它是将列表中的所有缓冲区连接在一起的结果。

`Buffer.compare(buf1, buf2)` 与 `buf1.compare(buf2)` 相同。对于对缓冲区数组进行排序很有用。