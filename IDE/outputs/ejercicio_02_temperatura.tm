* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
* read input
  2:    IN 0,0,0
* store input
  3:    ST 0,0(5)
  4:    LD 0,0(5)
  5:   LDC 1,1000(0)
  6:   MUL 0,0,1
  7:    ST 0,-1(6)
  8:   LDC 0,4000(0)
  9:    ST 0,-2(6)
 10:    LD 1,-1(6)
 11:   LDC 0,1000(0)
 12:   MUL 0,1,0
 13:    ST 0,-1(6)
 14:    LD 1,-2(6)
 15:    LD 0,-1(6)
 16:   DIV 0,0,1
 17:    ST 0,-1(6)
 18:   LDC 0,40000(0)
 19:    LD 1,-1(6)
 20:   ADD 0,1,0
* store assignment
 21:    ST 0,1(5)
 22:    LD 0,1(5)
* OUTPUT_TYPE real
* write output
 23:   OUT 0,0,0
 24:  HALT 0,0,0
