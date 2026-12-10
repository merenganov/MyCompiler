* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBlbCBudW1lcm8gZGUgc29uaWRvcyBkZWwgZ3JpbGxvIHBvciBtaW51dG86IA==
* text output metadata event
  2:   LDA 0,0(0)
* read input
  3:    IN 0,0,0
* store input
  4:    ST 0,0(5)
  5:    LD 0,0(5)
  6:    ST 0,-1(6)
  7:   LDC 0,0(0)
  8:    LD 1,-1(6)
  9:   SUB 0,1,0
 10:   JGE 0,2(7)
 11:   LDC 0,0(0)
 12:   LDA 7,1(7)
 13:   LDC 0,1(0)
* if false
 14:   JEQ 0,22(7)
 15:    LD 0,0(5)
 16:   LDC 1,1000(0)
 17:   MUL 0,0,1
 18:    ST 0,-1(6)
 19:   LDC 0,4000(0)
 20:    ST 0,-2(6)
 21:    LD 1,-1(6)
 22:   LDC 0,1000(0)
 23:   MUL 0,1,0
 24:    ST 0,-1(6)
 25:    LD 1,-2(6)
 26:    LD 0,-1(6)
 27:   DIV 0,0,1
 28:    ST 0,-1(6)
 29:   LDC 0,40000(0)
 30:    LD 1,-1(6)
 31:   ADD 0,1,0
* store assignment
 32:    ST 0,1(5)
* OUTPUT_TEXT_B64 1/1 VGVtcGVyYXR1cmEgZW4gZ3JhZG9zIEZhaHJlbmhlaXQ6IA==
* text output metadata event
 33:   LDA 0,0(0)
 34:    LD 0,1(5)
* OUTPUT_TYPE real
* write output
 35:   OUT 0,0,0
* end if
 36:   LDA 7,1(7)
* OUTPUT_TEXT_B64 1/1 RXJyb3I6IEVsIG51bWVybyBkZSBzb25pZG9zIG5vIHB1ZWRlIHNlciBuZWdhdGl2by4=
* text output metadata event
 37:   LDA 0,0(0)
 38:  HALT 0,0,0
