# WebGL - 绘图模式

* * *

在上一章（第12章）中，我们讨论了如何使用WebGL绘制三角形。除了三角形之外，WebGL 还支持各种其他绘制模式。本章介绍WebGL支持的绘图模式。

## 模式参数

让我们看一下方法的语法：**drawElements()**和draw **Arrays()**。

```
void drawElements(enum mode, long count, enum type, long offset);

void drawArrays(enum mode, int first, long count);

```

如果您清楚地观察到，这两种方法都接受参数**mode**。使用此参数，程序员可以选择WebGL中的绘图模式。

WebGL提供的绘图模式如下表所示。

| 先生。 | 模式及说明 |
| 1 | **总积分**绘制一系列点。 |
| 2 | **GL.LINES**绘制一系列不相连的线段（单条线）。 |
| 3 | **gl.LINE_STRIP**绘制一系列相连的线段。 |
| 4 | **gl.LINE_LOOP**绘制一系列相连的线段。它还连接第一个和最后一个顶点以形成循环。 |
| 5 | **三角形**绘制一系列单独的三角形。 |
| 6 | **gl.TRIANGLE_STRIP**以条带方式绘制一系列相连的三角形。 |
| 7 | **gl.TRIANGLE_FAN**以扇形方式绘制一系列共享第一个顶点的相连三角形。 |

## 示例 – 绘制三条平行线

以下示例演示如何使用**gl.LINES**绘制三条平行线。

[*现场演示*](http://tpcg.io/I1nlCB) *```
<!doctype html>
<html>
   <body>
      <canvas width = "300" height = "300" id = "my_Canvas"></canvas>

      <script>
         /*======= Creating a canvas =========*/

         var canvas = document.getElementById('my_Canvas');
         var gl = canvas.getContext('experimental-webgl');

         /*======= Defining and storing the geometry ======*/

         var vertices = [
            -0.7,-0.1,0,
            -0.3,0.6,0,
            -0.3,-0.3,0,
            0.2,0.6,0,
            0.3,-0.3,0,
            0.7,0.6,0 
         ]

         // Create an empty buffer object
         var vertex_buffer = gl.createBuffer();

         // Bind appropriate array buffer to it
         gl.bindBuffer(gl.ARRAY_BUFFER, vertex_buffer);

         // Pass the vertex data to the buffer
         gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(vertices), gl.STATIC_DRAW);

         // Unbind the buffer
         gl.bindBuffer(gl.ARRAY_BUFFER, null);

         /*=================== Shaders ====================*/

         // Vertex shader source code
         var vertCode =
            'attribute vec3 coordinates;' +
            'void main(void) {' +
               ' gl_Position = vec4(coordinates, 1.0);' +
            '}';

         // Create a vertex shader object
         var vertShader = gl.createShader(gl.VERTEX_SHADER);

         // Attach vertex shader source code
         gl.shaderSource(vertShader, vertCode);

         // Compile the vertex shader
         gl.compileShader(vertShader);

         // Fragment shader source code
         var fragCode =
            'void main(void) {' +
               'gl_FragColor = vec4(0.0, 0.0, 0.0, 0.1);' +
            '}';

         // Create fragment shader object
         var fragShader = gl.createShader(gl.FRAGMENT_SHADER);

         // Attach fragment shader source code
         gl.shaderSource(fragShader, fragCode);

         // Compile the fragmentt shader
         gl.compileShader(fragShader);

         // Create a shader program object to store
         // the combined shader program
         var shaderProgram = gl.createProgram();

         // Attach a vertex shader
         gl.attachShader(shaderProgram, vertShader);

         // Attach a fragment shader
         gl.attachShader(shaderProgram, fragShader);

         // Link both the programs
         gl.linkProgram(shaderProgram);

         // Use the combined shader program object
         gl.useProgram(shaderProgram);

         /*======= Associating shaders to buffer objects ======*/

         // Bind vertex buffer object
         gl.bindBuffer(gl.ARRAY_BUFFER, vertex_buffer);

         // Get the attribute location
         var coord = gl.getAttribLocation(shaderProgram, "coordinates");

         // Point an attribute to the currently bound VBO
         gl.vertexAttribPointer(coord, 3, gl.FLOAT, false, 0, 0);

         // Enable the attribute
         gl.enableVertexAttribArray(coord);

         /*============ Drawing the triangle =============*/

         // Clear the canvas
         gl.clearColor(0.5, 0.5, 0.5, 0.9);

         // Enable the depth test
         gl.enable(gl.DEPTH_TEST);

         // Clear the color and depth buffer
         gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);

         // Set the view port
         gl.viewport(0,0,canvas.width,canvas.height);

         // Draw the triangle
         gl.drawArrays(gl.LINES, 0, 6);

         // POINTS, LINE_STRIP, LINE_LOOP, LINES,
         // TRIANGLE_STRIP,TRIANGLE_FAN, TRIANGLES
      </script>
   </body>
</html>

```

如果运行此示例，它将产生以下输出 -

[/webgl/src/three_parallel_lines.htm](/webgl/src/three_parallel_lines.htm)

## 绘图模式

**在上面的程序中，如果将drawArrays()**的模式替换为以下绘图模式之一，则每次都会产生不同的输出。

| 绘图模式 | 输出 |
| LINE_STRIP | ![线带](img/85f028ed2c44a5d765b90a2c07219656.png) |
| LINE_LOOP | ![线路循环](img/bdf12ea55663b6c2caac1713945e6867.png) |
| 三角带 | ![三角带](img/1faaf708fb8959665e415b0405e0fdcf.png) |
| 三角扇形 | ![三角扇](img/747add0bdb9354cf7fcc0202c47514e1.png) |
| 三角形 | ![三角形](img/b2e2cb9c3286ec53f3cf236b1bb301b8.png) |*