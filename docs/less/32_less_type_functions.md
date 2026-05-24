# LESS - 类型函数

* * *

在本章中，我们将了解LESS 中**类型函数**的重要性。它们用于确定值的类型。

下表显示了LESS 中使用的*类型函数。*

| 先生。 | 类型 功能及说明 | 例子 |
| 1 | **是编号**它接受一个值作为参数，如果是数字则返回*true ，否则返回**false*。 |  
```
isnumber(1234);       // true
isnumber(24px);       // true
isnumber(7.8%);       // true
isnumber(#fff);       // false
isnumber(red);        // false
isnumber("variable"); // false
isnumber(keyword);    // false
isnumber(url(...));   // false

```

 |
| 2 | **是字符串**它接受一个值作为参数，如果是字符串则返回*true ，否则返回**false*。 |  
```
isstring("variable"); // true
isstring(1234);       // false
isstring(24px);       // false
isstring(7.8%);       // false
isstring(#fff);       // false
isstring(red);        // false
isstring(keyword);    // false
isstring(url(...));   // false

```

 |
| 3 | **彩色**它接受一个值作为参数，如果值是颜色则返回*true*，否则返回*false 。* |  
```
iscolor(#fff);        // true
iscolor(red);         // true
iscolor(1234);        // false
iscolor(24px);        // false
iscolor(7.8%);        // false
iscolor("variable");  // false
iscolor(keyword);     // false
iscolor(url(...));    // false

```

 |
| 4 | **是关键字**它接受一个值作为参数，如果 value 是关键字则返回*true*，否则返回*false 。* |  
```
iskeyword(keyword);   // true
iskeyword(1234);      // false
iskeyword(24px);      // false
iskeyword(7.8%);      // false
iskeyword(#fff);      // false
iskeyword(red) ;      // false
iskeyword("variable");// false
iskeyword(url(...));  // false

```

 |
| 5 | **伊苏尔**它接受一个值作为参数，如果值是 url，则返回*true*；如果不是，则返回*false 。* |  
```
isurl(url(...));      // true
isurl(keyword);       // false
isurl(1234);          // false
isurl(24px);          // false
isurl(7.8%);          // false
isurl(#fff);          // false
isurl(red) ;          // false
isurl("variable");    // false

```

 |
| 6 | **像素**它采用一个值作为参数，如果值是以像素为单位的数字，则返回*true ，否则返回**false*。 |  
```
ispixel(24px);          // true
ispixel(1234);          // false
ispixel(7.8%);          // false
ispixel(keyword);       // false
ispixel(#fff);          // false
ispixel(red) ;          // false
ispixel("variable");    // false
ispixel(url(...));      // false

```

 |
| 7 | **伊塞姆**它采用一个值作为参数，如果 value 是 em 值，则返回*true*，否则返回*false 。* |  
```
isem(0.5em);            // true
isem(1234);             // false
isem(24px);             // false
isem(keyword);          // false
isem(#fff);             // false
isem(red) ;             // false
isem("variable");       // false
isem(url(...));         // false

```

 |
| 8 | **是百分比**它接受一个值作为参数，如果值是百分比，则返回*true*；如果值不是百分比，则返回*false 。* |  
```
ispercentage(7.5%);       // true
ispercentage(url(...));   // false
ispercentage(keyword);    // false
ispercentage(1234);       // false
ispercentage(24px);       // false
ispercentage(#fff);       // false
ispercentage(red) ;       // false
ispercentage("variable"); // false

```

 |
| 9 | **单位**如果值是作为参数提供的指定单位的数字，则返回*true* ；如果值不是指定单位的数字，则返回*false 。* |  
```
isunit(10px, px);       // true
isunit(5rem, rem);      // true
isunit(7.8%, '%');      // true
isunit(2.2%, px);       // false
isunit(24px, rem);      // false
isunit(48px, "%");      // false
isunit(1234, em);       // false
isunit(#fff, pt);       // false
isunit("mm", mm);       // false

```

 |
| 10 | **规则集**它采用一个值作为参数，如果值是规则集，则返回*true ，否则返回**false*。 |  
```
@rules: {
   color: green;
}

isruleset(@rules);      // true
isruleset(1234);        // false
isruleset(24px);        // false
isruleset(7.8%);        // false
isruleset(#fff);        // false
isruleset(blue);        // false
isruleset("variable");  // false
isruleset(keyword);     // false
isruleset(url(...));    // false

```

 |