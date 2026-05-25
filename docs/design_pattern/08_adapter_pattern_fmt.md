# 设计模式-适配器模式

适配器模式充当两个不兼容接口之间的桥梁。这种类型的设计模式属于结构模式，因为这种模式结合了两个独立接口的功能。

此模式涉及单个类，该类负责连接独立或不兼容接口的功能。现实生活中的一个例子是读卡器，它充当存储卡和笔记本电脑之间的适配器。将存储卡插入读卡器，再将读卡器插入笔记本电脑，这样笔记本电脑就可以读取存储卡了。

我们通过以下示例演示适配器模式的使用，其中音频播放器设备只能播放 mp3 文件，并且希望使用能够播放 vlc 和 mp4 文件的高级音频播放器。

## 执行

我们有一个`MediaPlayer`接口和一个实现`MediaPlayer`接口的具体类`AudioPlayer`。`AudioPlayer`默认可以播放mp3格式的音频文件。

我们有另一个接口`AdvancedMediaPlayer`和实现`AdvancedMediaPlayer`接口的具体类。这些类可以播放vlc和mp4格式的文件。

我们想让`AudioPlayer`也能播放其他格式。为了实现这一点，我们创建了一个适配器类`MediaAdapter`，它实现`MediaPlayer`接口并使用`AdvancedMediaPlayer`对象来播放所需的格式。

`AudioPlayer`使用适配器类`MediaAdapter`向其传递所需的音频类型，而不知道可以播放所需格式的实际类。`AdapterPatternDemo`，我们的演示类将使用`AudioPlayer`类来播放各种格式。

![适配器模式 UML 图](img/f839bf52c81ce94694087c37bdba1923.png)

## 步骤1

为媒体播放器和高级媒体播放器创建接口。

*媒体播放器.java*

```java
public interface MediaPlayer {
   public void play(String audioType, String fileName);
}
```

*高级媒体播放器.java*

```java
public interface AdvancedMediaPlayer {	
   public void playVlc(String fileName);
   public void playMp4(String fileName);
}
```

## 步骤2

创建实现`AdvancedMediaPlayer`接口的具体类。

*VlcPlayer.java*

```java
public class VlcPlayer implements AdvancedMediaPlayer{
   @Override
   public void playVlc(String fileName) {
      System.out.println("Playing vlc file. Name: "+ fileName);		
   }

   @Override
   public void playMp4(String fileName) {
      //do nothing
   }
}
```

*Mp4Player.java*

```java
public class Mp4Player implements AdvancedMediaPlayer{

   @Override
   public void playVlc(String fileName) {
      //do nothing
   }

   @Override
   public void playMp4(String fileName) {
      System.out.println("Playing mp4 file. Name: "+ fileName);		
   }
}
```

## 步骤3

创建实现`MediaPlayer`接口的适配器类。

*媒体适配器.java*

```java
public class MediaAdapter implements MediaPlayer {

   AdvancedMediaPlayer advancedMusicPlayer;

   public MediaAdapter(String audioType){

      if(audioType.equalsIgnoreCase("vlc") ){
         advancedMusicPlayer = new VlcPlayer();			

      }else if (audioType.equalsIgnoreCase("mp4")){
         advancedMusicPlayer = new Mp4Player();
      }	
   }

   @Override
   public void play(String audioType, String fileName) {

      if(audioType.equalsIgnoreCase("vlc")){
         advancedMusicPlayer.playVlc(fileName);
      }
      else if(audioType.equalsIgnoreCase("mp4")){
         advancedMusicPlayer.playMp4(fileName);
      }
   }
}
```

## 步骤4

创建实现`MediaPlayer`接口的具体类。

*音频播放器.java*

```java
public class AudioPlayer implements MediaPlayer {
   MediaAdapter mediaAdapter; 

   @Override
   public void play(String audioType, String fileName) {		

      //inbuilt support to play mp3 music files
      if(audioType.equalsIgnoreCase("mp3")){
         System.out.println("Playing mp3 file. Name: " + fileName);			
      } 

      //mediaAdapter is providing support to play other file formats
      else if(audioType.equalsIgnoreCase("vlc") || audioType.equalsIgnoreCase("mp4")){
         mediaAdapter = new MediaAdapter(audioType);
         mediaAdapter.play(audioType, fileName);
      }

      else{
         System.out.println("Invalid media. " + audioType + " format not supported");
      }
   }   
}
```

## 步骤5

使用`AudioPlayer`播放不同类型的音频格式。

*AdapterPatternDemo.java*

```java
public class AdapterPatternDemo {
   public static void main(String[] args) {
      AudioPlayer audioPlayer = new AudioPlayer();

      audioPlayer.play("mp3", "beyond the horizon.mp3");
      audioPlayer.play("mp4", "alone.mp4");
      audioPlayer.play("vlc", "far far away.vlc");
      audioPlayer.play("avi", "mind me.avi");
   }
}
```

## 步骤6

验证输出。

```
Playing mp3 file. Name: beyond the horizon.mp3
Playing mp4 file. Name: alone.mp4
Playing vlc file. Name: far far away.vlc
Invalid media. avi format not supported
```