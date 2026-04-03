from utils import Color


class Register:
    """16 bit * 16 寄存器组"""
    def __init__(self) -> None:
        self.register = [0b0000000000000000] * 16  # 16 个 16 bit 寄存器

    def _read(self, address: int) -> int:
        """读取寄存器"""
        return self.register[address]

    def _write(self, address: int, value: int) -> None:
        """写入寄存器"""
        self.register[address] = value & 0xFFFF

    def _print(self) -> None:
        """打印寄存器组"""
        for i in range(16):
            print(f'R{i}: {self.register[i]:04X}')

    def _clear(self) -> None:
        """清空寄存器组"""
        self.register = [0b0000000000000000] * 16


class ALU:
    """ALU"""
    def __init__(self) -> None:
        self.result = 0b0000000000000000  # ALU 结果
        self.zero = False  # 零标志位

    def _run(self, op: str, a: int, b: int) -> None:
        """ALU 执行运算"""
        if op == "ADD":
            self.result = (a + b) & 0xFFFF
        elif op == "SUB":
            self.result = (a - b) & 0xFFFF
        elif op == "MOV":
            self.result = b & 0xFFFF
        # 更新零标志
        self.zero = (self.result == 0)


class Memory:
    """内存"""
    def __init__(self) -> None:
        self.memory = [0b0000000000000000] * 64  # 64 个 16 bit 内存单元

    def _read(self, address: int) -> int:
        """读取内存"""
        return self.memory[address]

    def _write(self, address: int, value: int) -> None:
        """写入内存"""
        self.memory[address] = value & 0xFFFF

    def _print(self) -> None:
        """打印内存"""
        for i in range(64):
            print(f'M{i}: {self.memory[i]:016b}')

    def _clear(self) -> None:
        """清空内存"""
        self.memory = [0b0000000000000000] * 64


class PC:
    """程序计数器"""
    def __init__(self) -> None:
        self.pc = 0

    def _read(self) -> int:
        return self.pc

    def _add(self) -> None:
        self.pc += 1

    def _write(self, value: int) -> None:
        self.pc = value & 0x3F  # 6位地址

    def _print(self) -> None:
        print(f'PC: {self.pc:02d}')

    def _clear(self) -> None:
        self.pc = 0


class IR:
    """指令寄存器"""
    def __init__(self) -> None:
        self.ir = 0b0000000000000000

    def _read(self) -> int:
        return self.ir

    def _write(self, value: int) -> None:
        self.ir = value & 0xFFFF

    def _print(self) -> None:
        print(f'IR: {self.ir:016b}')

    def _clear(self) -> None:
        self.ir = 0b0000000000000000


class Control:
    """控制单元"""
    def __init__(self, register: Register, memory: Memory) -> None:
        self.register = register
        self.memory = memory
        self.pc = PC()
        self.ir = IR()
        self.alu = ALU()

        # 控制信号
        self.MemRead = False
        self.MemWrite = False
        self.RegWrite = False
        self.Jump = False
        self.Halt = False

    def _decode(self, instruction: int) -> None:
        """解析指令"""
        self.RegWrite = False
        self.MemRead = False
        self.MemWrite = False
        self.Jump = False

        self.OP = (instruction >> 12) & 0xF
        self.Rd = (instruction >> 8) & 0xF
        self.Rs = (instruction >> 4) & 0xF
        self.imm = instruction & 0xFF
        self.addr = instruction & 0x3F

        if self.OP == 0x0:  # LOAD
            self.RegWrite = True
        elif self.OP == 0x1:  # ADDR
            self.RegWrite = True
        elif self.OP == 0x2:  # STORE
            self.MemWrite = True
        elif self.OP == 0x3:  # JNZ
            self.Jump = True
        elif self.OP == 0x4:  # HALT
            self.Halt = True
        elif self.OP == 0x5:  # SUBR
            self.RegWrite = True
        elif self.OP == 0x6:  # ADDi
            self.RegWrite = True
        elif self.OP == 0x7:  # SUBi
            self.RegWrite = True

    def _execute(self) -> None:
        """执行指令"""
        if self.OP == 0x0:
            self.alu._run("MOV", 0, self.imm)
            self.register._write(self.Rd, self.alu.result)

        elif self.OP == 0x1:
            a = self.register._read(self.Rd)
            b = self.register._read(self.Rs)
            self.alu._run("ADD", a, b)
            self.register._write(self.Rd, self.alu.result)

        elif self.OP == 0x2:
            data = self.register._read(self.Rd)
            self.memory._write(self.addr, data)

        elif self.OP == 0x3:
            if not self.alu.zero:
                self.pc._write(self.addr)

        elif self.OP == 0x4:
            return

        elif self.OP == 0x5:
            a = self.register._read(self.Rd)
            b = self.register._read(self.Rs)
            self.alu._run("SUB", a, b)
            self.register._write(self.Rd, self.alu.result)

        elif self.OP == 0x6:
            a = self.register._read(self.Rd)
            self.alu._run("ADD", a, self.imm)
            self.register._write(self.Rd, self.alu.result)

        elif self.OP == 0x7:
            a = self.register._read(self.Rd)
            self.alu._run("SUB", a, self.imm)
            self.register._write(self.Rd, self.alu.result)

    def _run(self) -> None:
        """完整取指-译码-执行流程"""
        if self.Halt:
            return

        # 1. 取指
        self.MemRead = True
        Instruction = self.memory._read(self.pc._read())
        self.ir._write(Instruction)
        self.MemRead = False

        # 2. PC +=1
        self.pc._add()
        
        # 3. 译码
        self._decode(self.ir._read())

        # 4. 执行
        self._execute()

    def _clear(self) -> None:
        self.pc._clear()
        self.ir._clear()
        self.alu.__init__()
        self.MemRead = False
        self.MemWrite = False
        self.RegWrite = False
        self.Jump = False
        self.Halt = False


class CPU:
    """CPU"""
    def __init__(self, memory: Memory) -> None:
        self.memory = memory
        self.register = Register()
        self.control = Control(self.register, self.memory)

    def _run(self) -> None:
        self.control._run()

    def _clear(self) -> None:
        self.memory._clear()
        self.register._clear()
        self.control._clear()

    def _print(self) -> None:
        print(f"\n{Color.BLUE}📍 CPU 状态：{Color.RESET}")
        print(f"   PC  : {Color.YELLOW}{self.control.pc._read():02d}{Color.RESET}", end="  ")
        print(f"IR  : {Color.YELLOW}{self.control.ir._read():016b}{Color.RESET}")
        print(f"   寄存器：", end="")
        for i in range(8):
            print(f"R{i}:{Color.GREEN}{self.register._read(i):04X}{Color.RESET} ", end="")
        print()
        print(f"           ", end="")
        for i in range(8, 16):
            print(f"R{i}:{Color.GREEN}{self.register._read(i):04X}{Color.RESET} ", end="")
        print()