# BabylonJS - 镜头光晕

* * *

当光线散射并落在图像上时，您会看到不同的图像，外观和颜色也会发生变化。当您开发游戏来展示真实的灯光效果时，会使用镜头光晕。考虑一下落在镜子上的太阳光线，看到的效果通常称为镜头光晕。

## 句法

以下是创建镜头光晕的语法 -

```
var lensFlareSystem = new BABYLON.LensFlareSystem("lensFlareSystem", light0, scene);

```

## 参数

考虑以下参数来创建镜头光晕 -

*   **名称**- 给lensflare系统的名称。

*   **光**- 这可以是光源或相机。

*   **Scene** - 将添加镜头光晕的场景。

要将耀斑添加到场景中，请执行以下命令 -

```
var flare1 = new BABYLON.LensFlare(0.5, 0.15, new BABYLON.Color3(1, 1, 1), "images/sun1.png", lensFlareSystem);

```

*   **大小**- 0 到 1 之间的浮动值。

*   **位置**- 镜头光斑的源（发射器）（可以是相机、灯光或网格）。

*   **Lensflaresystem** - 使用lensflaresystem 类创建的对象。

## 演示

```
<!doctype html>
<html>
   <head>
      <meta charset = "utf-8">
      <title>BabylonJs - Basic Element-Creating Scene</title>
      <script src = "babylon.js"></script>
      <style>
         canvas {width: 100%; height: 100%;}
      </style>
   </head>

   <body>
      <canvas id = "renderCanvas"></canvas>
      <script type = "text/javascript">
         var canvas = document.getElementById("renderCanvas");
         var engine = new BABYLON.Engine(canvas, true);

         var createScene  = function() {
            var scene = new BABYLON.Scene(engine);
            scene.clearColor = BABYLON.Color3.Gray();
            var camera = new BABYLON.ArcRotateCamera(
               "Camera", -Math.PI / 2, 1.5, 15, BABYLON.Vector3.Zero(), scene);
            camera.attachControl(canvas, false);

            var light1 = new BABYLON.HemisphericLight("light1", new BABYLON.Vector3(0, -1, 0), scene);
            light1.groundColor = new BABYLON.Color3(0.2, 0.2, 0.2);
            light1.intensity = 0.5;

            var bigdiamond = BABYLON.Mesh.CreateSphere("sphere", 32,6, scene);
            bigdiamond.visibility = 0.6;
            var dmat = new BABYLON.StandardMaterial("dmat", scene);
            dmat.diffuseColor = BABYLON.Color3.Blue();

            var texture = new BABYLON.Texture("images/earth.jpg", scene);
            dmat.diffuseTexture = texture;		
            dmat.specularColor = BABYLON.Color3.White();
            bigdiamond.material = dmat;

            var lensflare1 = new BABYLON.LensFlareSystem("lensFlareSystem", camera, scene);
            var flare1 = new BABYLON.LensFlare(
               Math.random(), 0.15, new BABYLON.Color3(1, 1, 1), "images/sun1.png", lensflare1);

            var lensflare2 = new BABYLON.LensFlareSystem("lensFlareSystem", camera, scene);
            var flare2 = new BABYLON.LensFlare(
               Math.random()/2, 0.1, new BABYLON.Color3(1, 0, 0), "images/sun1.png", lensflare2);

            var lensflare3 = new BABYLON.LensFlareSystem("lensFlareSystem", camera, scene);
            var flare3 = new BABYLON.LensFlare(
               Math.random()/8, 0.1, new BABYLON.Color3(1, 0, 1), "images/sun1.png", lensflare3);

            var lensflare4 = new BABYLON.LensFlareSystem("lensFlareSystem", camera, scene);
            var flare4 = new BABYLON.LensFlare(
               Math.random()/12, 0.1, new BABYLON.Color3(0, 1, 0), "images/sun1.png", lensflare4);

            scene.registerBeforeRender(function() {
               scene.getCameraByID("Camera").alpha += 0.01;
            });		
            return scene;
         };
         var scene = createScene();
         engine.runRenderLoop(function() {
            scene.render();
         });
      </script>
   </body>
</html>

```

## 输出

上面的代码行生成以下输出 -

![镜头光晕](img/2e42bf66010eefc7f4d8d2c96a89a152.png)

### 地球.jpg

![地球](img/f0f0f0ce987b7b53563751c5b5ad896b.png)

### 图片/sun1.png

![太阳1](img/30a667990d90c03b2fdba699309771ce.png)