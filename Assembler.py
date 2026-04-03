from CPU import Memory

Instruction_to_binary = {
    'LOAD': 0x0, # LOAD Rd, imm
    'ADDR': 0x1, # ADDR Rd, Rs
    'STORE': 0x2, # STORE Rd, addr
    'JNZ': 0x3, # JNZ addr
    'HALT': 0x4, # HALT
    'SUBR': 0x5, # SUBR Rd, Rs
    'ADDi': 0x6, # ADDi Rd, imm
    'SUBi': 0x7, # SUBi Rd, imm
}

Register_to_binary = {
    'R0': 0x0, 'R1': 0x1, 'R2': 0x2, 'R3': 0x3,
    'R4': 0x4, 'R5': 0x5, 'R6': 0x6, 'R7': 0x7,
    'R8': 0x8, 'R9': 0x9, 'R10': 0xA, 'R11': 0xB,
    'R12': 0xC, 'R13': 0xD, 'R14': 0xE, 'R15': 0xF,
}

Immediates_to_binary = {f'#{i}': i for i in range(256)}


class Assembler:
    """汇编器"""
    def __init__(self, memory: Memory) -> None:
        self.memory = memory

    def _assemble_instruction(self, instruction: str) -> bin:
        """汇编指令"""
        parts = instruction.replace(',', ' ').split()
        opt = parts[0]

        if opt == 'LOAD':
            if parts[2].startswith('#'): # LOAD Rd, imm
                return (Instruction_to_binary[opt] << 12) | \
                       (Register_to_binary[parts[1]] << 8) | \
                       Immediates_to_binary[parts[2]]
            elif parts[2].startswith('R'): # LOAD Rd, addr
                return (Instruction_to_binary[opt] << 12) | \
                       (Register_to_binary[parts[1]] << 8) | \
                       (Register_to_binary[parts[2]] << 4)

        elif opt in ['ADDR', 'SUBR']:
            return (Instruction_to_binary[opt] << 12) | \
                   (Register_to_binary[parts[1]] << 8) | \
                   (Register_to_binary[parts[2]] << 4)

        elif opt in ['ADDi', 'SUBi']:
            return (Instruction_to_binary[opt] << 12) | \
                   (Register_to_binary[parts[1]] << 8) | \
                   Immediates_to_binary[parts[2]]

        elif opt == 'STORE': # STORE Rd, addr
            return (Instruction_to_binary[opt] << 12) | \
                   (Register_to_binary[parts[1]] << 8) | \
                   Immediates_to_binary[parts[2]]

        elif opt == 'JNZ': # JNZ addr
            return (Instruction_to_binary[opt] << 12) | int(parts[1], 16) # 16进制转十进制

        elif opt == 'HALT': # HALT
            return Instruction_to_binary[opt] << 12

    def _load_asm(self, path):
        self.memory._clear() # 清空内存
        addr = 0 # 内存地址
        with open(path, 'r') as f:
            for line in f:
                line = line.split(';')[0].strip()
                if line:
                    bin_instruction = self._assemble_instruction(line)
                    print(f'{line} -> {bin_instruction}, {bin_instruction:016b}')
                    self.memory._write(addr, bin_instruction)
                    addr += 1 # 内存地址增加1