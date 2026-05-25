# 科尔多瓦 - 全球化

该插件用于获取有关用户的区域语言、日期和时区、货币等信息。

## 第 1 步 - 安装全球化插件

打开`命令提示符`并通过键入以下代码安装插件

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-globalization
```

## 第 2 步 - 添加按钮

我们将向`index.html`添加几个按钮，以便能够调用稍后创建的不同方法。

```
<button id = "getLanguage">LANGUAGE</button>
<button id = "getLocaleName">LOCALE NAME</button>
<button id = "getDate">DATE</button>
<button id = "getCurrency">CURRENCY</button>
```

## 第 3 步 - 添加事件监听器

事件侦听器将添加到`index.js`文件中的`getDeviceReady`函数内，以确保我们的应用程序和 Cordova 在开始使用之前已加载。

```
document.getElementById("getLanguage").addEventListener("click", getLanguage);
document.getElementById("getLocaleName").addEventListener("click", getLocaleName);
document.getElementById("getDate").addEventListener("click", getDate);
document.getElementById("getCurrency").addEventListener("click", getCurrency);
```

## 步骤 4A - 语言功能

我们使用的第一个函数返回客户端设备的 BCP 47 语言标签。我们将使用`getPreferredLanguage`方法。该函数有两个参数 `onSuccess` 和 `onError`。我们在`index.js`中添加这个函数。

```
function getLanguage() {
   navigator.globalization.getPreferredLanguage(onSuccess, onError);

   function onSuccess(language) {
      alert('language: ' + language.value + '\n');
   }

   function onError(){
      alert('Error getting language');
   }
}
```

一旦我们按下`语言`按钮，警报就会显示在屏幕上。

![Cordova 全球化语言](img/1dc0860e8df5b3ee2adfef0e2c34a375.png)

## 步骤 4B - 区域设置函数

此函数返回客户端本地设置的 BCP 47 标记。该函数与我们之前创建的函数类似。唯一的区别是我们这次使用`getLocaleName`方法。

```
function getLocaleName() {
   navigator.globalization.getLocaleName(onSuccess, onError);

   function onSuccess(locale) {
      alert('locale: ' + locale.value);
   }

   function onError(){
      alert('Error getting locale');
   }
}
```

当我们单击`“区域设置”`按钮时，警报将显示我们的区域设置标记。

![Cordova 全球化区域设置](img/ff1b37a0385c828d044ba93f754eb1a0.png)

## 步骤 4C - 日期函数

此函数用于根据客户端的区域设置和时区设置返回日期。`date`参数是当前日期，`options`参数是可选的。

```
function getDate() {
   var date = new Date();

   var options = {
      formatLength:'short',
      selector:'date and time'
   }
   navigator.globalization.dateToString(date, onSuccess, onError, options);

   function onSuccess(date) {
      alert('date: ' + date.value);
   }

   function onError(){
      alert('Error getting dateString');
   }
}
```

我们现在可以运行应用程序并按`日期`按钮查看当前日期。

![科尔多瓦全球化日期](img/e5d0a140887fa527fccbb7303cdc9271.png)

我们将展示的最后一个函数是根据客户端的设备设置和 ISO 4217 货币代码返回货币值。可以看到概念是一样的。

```
function getCurrency() {
   var currencyCode = 'EUR';
   navigator.globalization.getCurrencyPattern(currencyCode, onSuccess, onError);

   function onSuccess(pattern) {
      alert('pattern: '  + pattern.pattern  + '\n' +
         'code: '     + pattern.code     + '\n' +
         'fraction: ' + pattern.fraction + '\n' +
         'rounding: ' + pattern.rounding + '\n' +
         'decimal: '  + pattern.decimal  + '\n' +
         'grouping: ' + pattern.grouping);
   }

   function onError(){
      alert('Error getting pattern');
   }
}
```

货币`按钮`将触发警报，向用户显示货币模式。

![科尔多瓦全球化货币](img/7cf0c51c564c585ae5f97d6f53c08073.png)

该插件提供了其他方法。您可以在下表中看到所有内容。

| 方法 | 参数 | 细节 |
| --- | --- | --- |
| `getPreferredLanguage` | `onSuccess`, `onError` | 返回客户端的当前语言。 |
| `getLocaleName` | `onSuccess`, `onError` | 返回客户端当前的区域设置。 |
| `dateToString` | `date`, `onSuccess`, `onError`, `options` | 根据客户端的区域设置和时区返回日期。 |
| `stringToDate` | `dateString`, `onSuccess`, `onError`, `options` | 根据客户端的设置解析日期。 |
| `getCurrencyPattern` | `currencyCode`, `onSuccess`, `onError` | 返回客户的货币模式。 |
| `getDatePattern` | `onSuccess`, `onError`, `options` | 返回客户端的日期模式。 |
| `getDateNames` | `onSuccess`, `onError`, `options` | 根据客户端的设置返回月份、周或天的名称数组。 |
| `isDayLightSavingsTime` | `date`, `onSuccess`, `onError` | 用于根据客户端的时区和日历确定夏令时是否有效。 |
| `getFirstDayOfWeek` | `onSuccess`, `onError` | 根据客户端设置返回一周的第一天。 |
| `numberToString` | `number`, `onSuccess`, `onError`, `options` | 根据客户端的设置返回数字。 |
| `stringToNumber` | `string`, `onSuccess`, `onError`, `options` | 根据客户端的设置解析数字。 |
| `getNumberPattern` | `onSuccess`, `onError`, `options` | 根据客户端的设置返回数字模式。 |