* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBtYXRyaWN1bGEgKDYgZGlnaXRvcyk6IA==
* text output metadata event
  2:   LDA 0,0(0)
* read input
  3:    IN 0,0,0
* store input
  4:    ST 0,0(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBwcmltZXJhIGNhbGlmaWNhY2lvbjog
* text output metadata event
  5:   LDA 0,0(0)
* INPUT_TYPE real
* read input
  6:    IN 0,0,0
* store input
  7:    ST 0,1(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBzZWd1bmRhIGNhbGlmaWNhY2lvbjog
* text output metadata event
  8:   LDA 0,0(0)
* INPUT_TYPE real
* read input
  9:    IN 0,0,0
* store input
 10:    ST 0,2(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSB0ZXJjZXJhIGNhbGlmaWNhY2lvbjog
* text output metadata event
 11:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 12:    IN 0,0,0
* store input
 13:    ST 0,3(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBjdWFydGEgY2FsaWZpY2FjaW9uOiA=
* text output metadata event
 14:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 15:    IN 0,0,0
* store input
 16:    ST 0,4(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBxdWludGEgY2FsaWZpY2FjaW9uOiA=
* text output metadata event
 17:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 18:    IN 0,0,0
* store input
 19:    ST 0,5(5)
 20:    LD 0,1(5)
 21:    ST 0,-1(6)
 22:    LD 0,2(5)
 23:    LD 1,-1(6)
 24:   ADD 0,1,0
 25:    ST 0,-1(6)
 26:    LD 0,3(5)
 27:    LD 1,-1(6)
 28:   ADD 0,1,0
 29:    ST 0,-1(6)
 30:    LD 0,4(5)
 31:    LD 1,-1(6)
 32:   ADD 0,1,0
 33:    ST 0,-1(6)
 34:    LD 0,5(5)
 35:    LD 1,-1(6)
 36:   ADD 0,1,0
 37:    ST 0,-1(6)
 38:   LDC 0,5000(0)
 39:    ST 0,-2(6)
 40:    LD 1,-1(6)
 41:   LDC 0,1000(0)
 42:   MUL 0,1,0
 43:    ST 0,-1(6)
 44:    LD 1,-2(6)
 45:    LD 0,-1(6)
 46:   DIV 0,0,1
* store assignment
 47:    ST 0,6(5)
* OUTPUT_TEXT_B64 1/1 TWF0cmljdWxhOiA=
* text output metadata event
 48:   LDA 0,0(0)
 49:    LD 0,0(5)
* write output
 50:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 UHJvbWVkaW86IA==
* text output metadata event
 51:   LDA 0,0(0)
 52:    LD 0,6(5)
* OUTPUT_TYPE real
* write output
 53:   OUT 0,0,0
 54:  HALT 0,0,0
