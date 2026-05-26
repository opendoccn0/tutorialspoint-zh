# Google 图表 - 环境设置

在本章中，我们将讨论如何设置 Google Charts 库以用于 Web 应用程序开发。

## 安装谷歌图表

有两种使用 Google 图表的方法。

*   **下载** - 从 [https://developers.google.com/chart](https://developers.google.com/chart) 下载到本地并使用它。
*   **CDN 访问** - 您还可以访问 CDN。CDN 将使您能够访问世界各地的区域数据中心，在本例中为 Google Chart 托管 `https://www.gstatic.com/charts`。

### 使用下载的 Google 图表

使用以下脚本将 `googlecharts` JavaScript 文件包含在 HTML 页面中：

```html
<head>
   <script src = "/googlecharts/loader.js"></script>
</head>
```

### 使用CDN

> 在本教程中，我们使用 Google Chart 库的 CDN 版本。

使用以下脚本将 Google Chart JavaScript 文件包含在 HTML 页面中：

```html
<head>
   <script src = "https://www.gstatic.com/charts/loader.js"></script>
</head>
```