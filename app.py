from utils import *
from CPU import Memory, CPU
from Assembler import Assembler


if __name__ == '__main__':
    # 初始化硬件
    memory = Memory()
    assembler = Assembler(memory)
    cpu = CPU(memory)

    # 主循环
    while True:
        menu_board()
        option = input().strip()
        
        if option == '1':
            process_asm_file(cpu, assembler)
            input(f"\n{Color.CYAN}按回车返回主菜单...{Color.RESET}")
            cpu._clear()  # 执行完清空CPU状态
            
        elif option == '2':
            print(f"{Color.YELLOW}ℹ️  该功能暂未实现{Color.RESET}")
            
        elif option == '3':
            logout()
            
        else:
            print(f"{Color.RED}❌ 无效选项，请重新输入！{Color.RESET}")