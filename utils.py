# 颜色定义
class Color:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def menu_board():
    """菜单板"""
    print("\n" + "="*80)
    print(f"{Color.CYAN}{Color.BOLD}" + " "*25 + f"🖥️  CPU 仿真器 设计与实现 {Color.RESET}")
    print("="*80)
    print(f"{Color.YELLOW}📌 支持指令：{Color.RESET}LOAD ADDR STORE JNZ HALT SUBR ADDi SUBi")
    print(f"{Color.GREEN}1.{Color.RESET} 从汇编文件 .asm 运行程序")
    print(f"{Color.GREEN}2.{Color.RESET} 输入指令进行仿真（未实现）")
    print(f"{Color.GREEN}3.{Color.RESET} 退出程序")
    print("="*80)
    print(f"{Color.PURPLE}请选择功能：{Color.RESET}", end="")

def logout():
    """退出程序"""
    print(f"\n{Color.GREEN}✅ 程序已安全退出！{Color.RESET}")
    exit()
    
def process_asm_file(cpu, assembler):
    """处理汇编文件"""
    asm_file_path = input(f"\n{Color.PURPLE}请输入汇编文件路径：{Color.RESET}")
    
    # 1. 加载汇编到内存
    try:
        assembler._load_asm(asm_file_path)
        print(f"{Color.GREEN}✅ 汇编程序加载成功！{Color.RESET}")
    except FileNotFoundError:
        print(f"{Color.RED}❌ 文件不存在！{Color.RESET}")
        return
    except Exception as e:
        print(f"{Color.RED}❌ 汇编解析错误：{e}{Color.RESET}")
        return

    # 2. 循环执行指令，直到 HALT
    print(f"\n{Color.CYAN}🚀 开始执行程序...{Color.RESET}")
    print("-"*80)
    
    while not cpu.control.Halt:
        try:
            cpu.control._run()
            cpu._print()
        except Exception as e:
            print(f"{Color.RED}❌ 运行错误：{e}{Color.RESET}")
            return

    print("-"*80)
    print(f"{Color.GREEN}🏁 程序执行完毕（HALT）{Color.RESET}")