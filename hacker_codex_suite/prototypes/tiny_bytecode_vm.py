"""Runnable Scratch Prototype 2: Deterministic Stack Bytecode Virtual Machine."""


class TinyBytecodeVM:
    """Fuel-metered stack VM executing PUSH, ADD, MUL, CMP_LT, JMP_IF, HALT."""

    def execute(self, program: list[tuple], max_steps: int = 500) -> int:
        stack: list[int] = []
        ip = 0
        steps = 0
        while ip < len(program):
            steps += 1
            if steps > max_steps:
                raise RuntimeError("VM fuel exhausted")
            op, *arg = program[ip]
            ip += 1
            if op == "PUSH":
                stack.append(int(arg[0]))
            elif op == "ADD":
                b, a = stack.pop(), stack.pop()
                stack.append(a + b)
            elif op == "MUL":
                b, a = stack.pop(), stack.pop()
                stack.append(a * b)
            elif op == "DUP":
                stack.append(stack[-1])
            elif op == "JMP_IF":
                if stack.pop():
                    ip = int(arg[0])
            elif op == "HALT":
                break
            else:
                raise ValueError(f"Unknown opcode: {op}")
        return stack[-1] if stack else 0


if __name__ == "__main__":
    # Compute (6 * 7) + 10 = 52
    vm = TinyBytecodeVM()
    result = vm.execute([("PUSH", 6), ("PUSH", 7), ("MUL",), ("PUSH", 10), ("ADD",), ("HALT",)])
    assert result == 52
    print(f"PROTOTYPE:tiny_bytecode_vm:VERIFIED result={result}")
