# BabylonJS - 标准渲染管道

`StandardRenderingPipeline` 提供了一组与现实世界相关的后处理效果。有光效、光照效果等不同的后期处理效果。

在下面给出的示例中，您将看到各种效果，例如镜头效果、灯光的后期处理效果等。

它使用 HDR 立方体纹理，并且纹理必须是 `.hdr`。此纹理提供了旋转相机时可以看到的全景效果。

```javascript
var hdrTexture = new BABYLON.HDRCubeTexture("images/GravelPlaza_REF.hdr", scene, 512);
```

调用标准渲染管道类以通过以下代码行获得效果 -

```javascript
// Create rendering pipeline
var pipeline = new BABYLON.StandardRenderingPipeline("standard", scene, 1.0 / devicePixelRatio, null, [camera]);
pipeline.lensTexture = new BABYLON.Texture("images/lensdirt.jpg", scene)
```

在下面所示的演示中，我们将创建立方体纹理环境。我们将使用相同的地面网格并将标准渲染管道应用于整个场景。

纹理是使用 `lensTexture` 赋予的，它是一个图像，您可以在移动场景时看到相同的纹理。

## 演示

```html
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
            var camera = new BABYLON.ArcRotateCamera("Camera", -Math.PI / 4, Math.PI / 2.5, 200, BABYLON.Vector3.Zero(), scene);
            camera.attachControl(canvas, true);
            camera.minZ = 0.1;

            // Light
            new BABYLON.PointLight("point", new BABYLON.Vector3(0, 40, 0), scene);

            // Environment Texture
            var hdrTexture = new BABYLON.HDRCubeTexture("images/GravelPlaza_REF.hdr", scene, 512);

            // Skybox
            var hdrSkybox = BABYLON.Mesh.CreateBox("hdrSkyBox", 1000.0, scene);
            var hdrSkyboxMaterial = new BABYLON.PBRMaterial("skyBox", scene);
            hdrSkyboxMaterial.backFaceCulling = false;
            hdrSkyboxMaterial.reflectionTexture = hdrTexture.clone();
            hdrSkyboxMaterial.reflectionTexture.coordinatesMode = BABYLON.Texture.SKYBOX_MODE;
            hdrSkyboxMaterial.microSurface = 1.0;
            hdrSkyboxMaterial.cameraExposure = 0.6;
            hdrSkyboxMaterial.cameraContrast = 1.6;
            hdrSkyboxMaterial.disableLighting = true;
            hdrSkybox.material = hdrSkyboxMaterial;
            hdrSkybox.infiniteDistance = true;

            // Create mesh
            var woodbox = BABYLON.MeshBuilder.CreateBox("plane", { 
               width: 40, 
               height: 50, 
               depth: 65 
            }, scene);

            var wood = new BABYLON.PBRMaterial("wood", scene);
            wood.reflectionTexture = hdrTexture;
            wood.directIntensity = 1.5;
            wood.environmentIntensity = 0.5;
            wood.specularIntensity = 0.3;
            wood.cameraExposure = 0.9;
            wood.cameraContrast = 1.6;

            wood.reflectivityTexture = new BABYLON.Texture("images/reflectivity.png", scene);
            wood.useMicroSurfaceFromReflectivityMapAlpha = true;

            wood.albedoColor = BABYLON.Color3.White();
            wood.albedoTexture = new BABYLON.Texture("images/albedo.png", scene);
            woodbox.material = wood;

            // Create rendering pipeline
            var pipeline = new BABYLON.StandardRenderingPipeline("standard", scene, 1.0 / devicePixelRatio, null, [camera]);
            pipeline.lensTexture = new BABYLON.Texture("images/lensdirt.jpg", scene);

            // Return scene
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

创建 `images` 文件夹并将 `.hdr` 文件存储在其中。我们使用了[www.hdrlabs.com](http://www.hdrlabs.com/sibl/archive.html)中的 `images/GravelPlaza_REF.hdr` 。

您可以下载您选择的 `.hdr` 类型文件并在演示链接中使用。

## 输出

上面的代码行将生成以下输出 -

![标准渲染管线](img/331674d804259de9a8be2af892a5a220.png)

在此演示中，我们使用了图像`images/GravelPlaza_REF.hdr`、`images/reflectivity.png`、`images/albedo.png`、`images/lensdirt.jpg`。图片存储在本地的`images/`文件夹中，也粘贴在下面以供参考。您可以下载您选择的任何图像并在演示链接中使用。请注意，很难将 `.hdr` 文件粘贴到此处，因为它的大小非常大。

### 图片/reflectivity.png

![反射率](img/075d81c7f8938a08f1dda3a6ccbf953a.png)

### 图片/albedo.png

![反照率](img/d249823f630183b1b665bf9ebfa383d3.png)

### 图片/lensdirt.png

![镜头污垢](img/a409cef857631a7bee16250b40bdf940.png)