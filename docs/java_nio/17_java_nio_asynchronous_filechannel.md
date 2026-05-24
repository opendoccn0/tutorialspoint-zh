# Java NIO - AsynchronousFileChannel

* * *

我们知道Java NIO支持并发和多线程，这允许我们同时处理不同的通道。因此Java NIO包中负责此操作的API是AsynchronousFileChannel，它定义在NIO通道包下。因此限定名称对于 AsynchronousFileChannel 是**java.nio.channels.AsynchronousFileChannel**。

AsynchronousFileChannel 与 NIO 的 FileChannel 类似，不同之处在于该通道使文件操作能够异步执行，这与同步 I/O 操作不同，同步 I/O 操作中线程进入操作并等待请求完成。因此，异步通道可以安全使用由多个并发线程。

在异步中，请求由线程传递到操作系统内核以完成它，同时线程继续处理另一个作业。一旦内核的作业完成，它会向线程发出信号，然后线程确认该信号并中断当前作业并处理该作业。根据需要进行 I/O 作业。

为了实现并发，该通道提供了两种方法，一种是返回**java.util.concurrent.Future 对象，另一种是将****java.nio.channels.CompletionHandler**类型的对象传递给操作。

我们将通过示例一一理解这两种方法。

*   **Future 对象**- 在这个 Future 接口的实例中，从通道返回。在 Future 接口中，有**get()**方法，它返回异步处理的操作状态，在此基础上可以决定其他任务的进一步执行。我们可以还可以通过调用其**isDone**方法来检查任务是否完成。

## 例子

以下示例展示了如何使用 Future 对象并异步执行任务。

```
package com.java.nio;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.AsynchronousFileChannel;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.Future;

public class FutureObject {
   public static void main(String[] args) throws Exception {
      readFile();
   }
   private static void readFile() throws IOException, InterruptedException, ExecutionException {
      String filePath = "D:fileCopy.txt";
      printFileContents(filePath);
      Path path = Paths.get(filePath);		
      AsynchronousFileChannel channel =AsynchronousFileChannel.open(path, StandardOpenOption.READ);
      ByteBuffer buffer = ByteBuffer.allocate(400);
      Future<Integer> result = channel.read(buffer, 0); // position = 0
      while (! result.isDone()) {
         System.out.println("Task of reading file is in progress asynchronously.");
      }
      System.out.println("Reading done: " + result.isDone());
      System.out.println("Bytes read from file: " + result.get()); 
      buffer.flip();
      System.out.print("Buffer contents: ");
      while (buffer.hasRemaining()) {
         System.out.print((char) buffer.get());                
      }
      System.out.println(" ");
      buffer.clear();
      channel.close();
   }
   private static void printFileContents(String path) throws IOException {
      FileReader fr = new FileReader(path);
      BufferedReader br = new BufferedReader(fr);
      String textRead = br.readLine();
      System.out.println("File contents: ");
      while (textRead != null) {
         System.out.println("     " + textRead);
         textRead = br.readLine();
      }
   fr.close();
   br.close();
   }
}

```

## 输出

```
File contents: 
   To be or not to be?
   Task of reading file is in progress asynchronously.
   Task of reading file is in progress asynchronously.
   Reading done: true
   Bytes read from file: 19
   Buffer contents: To be or not to be? 

```

*   **完成处理程序**-

    这种方法非常简单，因为我们使用 CompletionHandler 接口并重写它的两个方法，一个是**completed()**方法，当I/O操作成功完成时调用，另一个是**failed()**方法，当I/O操作完成时调用失败。在此创建一个处理程序来消耗异步 I/O 操作的结果，因为一旦任务完成，则只有该处理程序具有执行的函数。

## 例子

以下示例展示了如何使用 CompletionHandler 异步执行任务。

```
package com.java.nio;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.AsynchronousFileChannel;
import java.nio.channels.CompletionHandler;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;

public class CompletionHandlerDemo {
   public static void main (String [] args) throws Exception {
      writeFile();
   }
   private static void writeFile() throws IOException {
      String input = "Content to be written to the file.";
      System.out.println("Input string: " + input);
      byte [] byteArray = input.getBytes();
      ByteBuffer buffer = ByteBuffer.wrap(byteArray);
      Path path = Paths.get("D:fileCopy.txt");
      AsynchronousFileChannel channel = AsynchronousFileChannel.open(path, StandardOpenOption.WRITE);
      CompletionHandler handler = new CompletionHandler() {
         @Override
         public void completed(Object result, Object attachment) {
            System.out.println(attachment + " completed and " + result + " bytes are written.");
         }
         @Override
         public void failed(Throwable exc, Object attachment) {
            System.out.println(attachment + " failed with exception:");
            exc.printStackTrace();
         }
      };
      channel.write(buffer, 0, "Async Task", handler);
      channel.close();
      printFileContents(path.toString());
   }
   private static void printFileContents(String path) throws IOException {
      FileReader fr = new FileReader(path);
      BufferedReader br = new BufferedReader(fr);
      String textRead = br.readLine();
      System.out.println("File contents: ");
      while (textRead != null) {
         System.out.println("     " + textRead);
         textRead = br.readLine();
      }
      fr.close();
      br.close();
   }
}

```

## 输出

```
Input string: Content to be written to the file.
Async Task completed and 34 bytes are written.
File contents: 
Content to be written to the file.

```