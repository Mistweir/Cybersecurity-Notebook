**Python 与 Web 基础（把日志分析函数化）**

·

    def read_lines(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.readlines()
        except FileNotFoundError:
            print("文件不存在:", path)
            return []
    
    
    def count_status(lines, status):
        count = 0
        for line in lines:
            if " " + str(status) in line:
                count += 1
        return count
    
    
    path = "../labs/sample_access.log"
    lines = read_lines(path)
    
    print("总行数:", len(lines))
    print("403 数量:", count_status(lines, 403))
    print("200 数量:", count_status(lines, 200))



理解：

第一个函数是读取文件并将内容变成行列表；

第二个函数是遍历列表，按状态码计数。



·





















附：

**1.关于`try`**

是用来做异常处理的语句。先尝试执行里面的代码，如果没有出错，就跳到`except`，继续执行后面的代码；如果执行中抛出`FileNotFoundError`，`try`里剩余代码不再执行，程序直接跳到对应的`except`，执行它的代码。

作用是：这里可能会出错，先提前约定出错时怎么办。它把“出错后直接中止”改成“转到except分支处理”。（只有try代码块内发生的异常才会被相应的except捕获；except匹配的类型不对，程序仍会报错）

**2.关于`for line in lines`**

意思是一次取出列表中的每一行，暂时存入变量`line`。循环。


