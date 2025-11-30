from rv32assembler import RISCVAssembler, print_results, export_hex

asm = RISCVAssembler()
with open("./test.asm", "r") as file:
  content = file.read()
  res = asm.assemble(content)
  print_results(res)
  export_hex(res)

