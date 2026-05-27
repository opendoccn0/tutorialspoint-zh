# 材质-文件图标

本章介绍了 Google 的（Material）文件图标的用法。假设`custom`是我们定义大小和颜色的 CSS 类名称，如下面给出的示例所示。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://fonts.googleapis.com/icon?family=Material+Icons" rel = "stylesheet">

<style>
         i.custom {font-size: 2em; color: green;}
      </style>

</head>

<body>
      <i class = "material-icons custom">accessibility</i>
   </body>

</html>
```

下表包含 Google 的（Material）文件图标的用法和结果。将上述程序的`<body>`标记替换为表中给出的代码以获得相应的输出 -

| 用法 | 结果 |
| --- | --- |
| `<i class="material-icons custom">附件</i>` | `依恋` |
| `<i class="material-icons custom">云</i>` | `云` |
| `<i class="material-icons custom">cloud_circle</i>` | `云圈` |
| `<i class="material-icons custom">cloud_done</i>` | `云完成` |
| `<i class="material-icons custom">cloud_download</i>` | `云下载` |
| `<i class="material-icons custom">cloud_off</i>` | `云关闭` |
| `<i class="material-icons custom">cloud_queue</i>` | `云队列` |
| `<i class="material-icons custom">cloud_upload</i>` | `云上传` |
| `<i class="material-icons custom">file_download</i>` | `文件下载` |
| `<i class="material-icons custom">file_upload</i>` | `上传文件` |
| `<i class="material-icons custom">文件夹</i>` | `文件夹` |
| `<i class="material-icons custom">folder_open</i>` | `文件夹_打开` |
| `<i class="material-icons custom">folder_shared</i>` | `文件夹_共享` |