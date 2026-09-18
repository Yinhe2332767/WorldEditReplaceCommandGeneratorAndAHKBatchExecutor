#Requires AutoHotkey v2.0
; 指定使用 AutoHotkey v2.0 或更高版本

; ================= 用户配置区域 =================
; txt 文件的完整路径。请根据实际情况修改。
FILE_PATH := "output.txt"

; 每条指令之间的间隔时间（毫秒）。如果指令太多，可以适当调大。
DELAY := 100

; 触发脚本的热键。这里设置为 F8。
TRIGGERKEY := "F8"
; ===============================================

; 设置发送模式为 Input，通常更快、更可靠
SendMode "Input"

; 定义热键
Hotkey TRIGGERKEY, RunCommands

RunCommands(*)
{
    global FILE_PATH, DELAY

    ; 检查文件是否存在
    if !FileExist(FILE_PATH) {
        MsgBox "找不到指令文件: " FILE_PATH
        return
    }

    ; 逐行读取文件
    Loop Read, FILE_PATH
    {
        ; A_LoopReadLine 是内置变量，代表当前读取到的行内容
        command := Trim(A_LoopReadLine)

        ; 跳过空行或注释行（以 # 开头）
        if (command = "" || SubStr(command, 1, 1) = "#")
            continue

        ; 如果按下 Esc 键，则中断脚本
        if GetKeyState("Escape", "P") {
            MsgBox "执行已中断。"
            return
        }

        ; --- 开始模拟输入 ---
        ; 1. 按下 't' 打开聊天框（Minecraft 默认键位）
        Send "t"
        Sleep 500 ; 等待聊天框打开

        ; 2. 输入指令内容
        SendText command

        ; 3. 按下回车发送指令
        Send "{Enter}"

        ; 4. 等待指令执行
        Sleep DELAY
    }

    MsgBox "所有指令执行完毕！"
}