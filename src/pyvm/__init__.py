"""
pyvm: Zero-dependency Bytecode Virtual Machine and Assembler
Built for CASHFLOW INFINITY / ATLAS NEXUS reference architectures.
"""

from .assembler import assemble
from .opcodes import Instruction, Opcode
from .vm import VirtualMachine

__all__ = ["Instruction", "Opcode", "VirtualMachine", "assemble"]
