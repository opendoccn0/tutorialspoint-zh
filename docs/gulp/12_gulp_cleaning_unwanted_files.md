# Gulp - 清理不需要的文件

* * *

在本章中，您将学习如何清理生成的文件。由于我们会自动生成文件，因此请确保在运行构建之前删除不必要的文件。这个过程称为**清洁**。del插件可以用于此目的**。**

## 安装del插件

在命令行中输入以下命令来安装插件。

```
npm install del --save-dev

```

## 声明依赖关系并创建任务

在配置文件**gulpfile.js**中，声明依赖项，如以下命令所示。

```
var del = require('del');

```

接下来，创建一个任务，如以下代码所示。

```
gulp.task('clean:build', function() {
   return del.sync('build');
});

```

上述任务将清理整个构建。clean 任务会清除所有图像捕获并删除构建中存在的所有旧文件。

可以仅清理特定的文件或文件夹，并保持其中一些不受影响，如以下代码所示。

```
gulp.task('clean:build', function() {
   //return del.sync('build');
   return del([
      'build/temp/',
      // instructs to clean temp folder
      '!build/package.json'
      // negate to instruct not to clean package.json file ]);
});

```

在上述任务中，仅清理**临时文件夹，而****package.json**保持不变。