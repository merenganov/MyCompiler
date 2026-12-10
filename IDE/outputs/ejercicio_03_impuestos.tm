* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBlbCBwcmVjaW8gYmFzaWNvIGRlbCBhcnRpY3VsbzogJA==
* text output metadata event
  2:   LDA 0,0(0)
* INPUT_TYPE real
* read input
  3:    IN 0,0,0
* store input
  4:    ST 0,0(5)
  5:   LDC 0,0(0)
* store assignment
  6:    ST 0,1(5)
  7:    LD 0,0(5)
  8:    ST 0,-1(6)
  9:   LDC 0,500000(0)
 10:    LD 1,-1(6)
 11:   SUB 0,1,0
 12:   JGT 0,2(7)
 13:   LDC 0,0(0)
 14:   LDA 7,1(7)
 15:   LDC 0,1(0)
* if false
 16:   JEQ 0,17(7)
 17:   LDC 0,6000(0)
 18:    ST 0,-1(6)
 19:    LD 0,0(5)
 20:    ST 0,-2(6)
 21:   LDC 0,40000(0)
 22:    LD 1,-2(6)
 23:   SUB 0,1,0
 24:    ST 0,-2(6)
 25:   LDC 0,500(0)
 26:    LD 1,-2(6)
 27:   MUL 0,1,0
 28:   LDC 1,1000(0)
* rescale fixed-point product
 29:   DIV 0,0,1
 30:    LD 1,-1(6)
 31:   ADD 0,1,0
* store assignment
 32:    ST 0,1(5)
* end if
 33:   LDA 7,49(7)
 34:    LD 0,0(5)
 35:    ST 0,-1(6)
 36:   LDC 0,40000(0)
 37:    LD 1,-1(6)
 38:   SUB 0,1,0
 39:   JGT 0,2(7)
 40:   LDC 0,0(0)
 41:   LDA 7,1(7)
 42:   LDC 0,1(0)
* if false
 43:   JEQ 0,17(7)
 44:   LDC 0,6000(0)
 45:    ST 0,-1(6)
 46:    LD 0,0(5)
 47:    ST 0,-2(6)
 48:   LDC 0,40000(0)
 49:    LD 1,-2(6)
 50:   SUB 0,1,0
 51:    ST 0,-2(6)
 52:   LDC 0,400(0)
 53:    LD 1,-2(6)
 54:   MUL 0,1,0
 55:   LDC 1,1000(0)
* rescale fixed-point product
 56:   DIV 0,0,1
 57:    LD 1,-1(6)
 58:   ADD 0,1,0
* store assignment
 59:    ST 0,1(5)
* end if
 60:   LDA 7,22(7)
 61:    LD 0,0(5)
 62:    ST 0,-1(6)
 63:   LDC 0,20000(0)
 64:    LD 1,-1(6)
 65:   SUB 0,1,0
 66:   JGT 0,2(7)
 67:   LDC 0,0(0)
 68:   LDA 7,1(7)
 69:   LDC 0,1(0)
* if false
 70:   JEQ 0,12(7)
 71:    LD 0,0(5)
 72:    ST 0,-1(6)
 73:   LDC 0,20000(0)
 74:    LD 1,-1(6)
 75:   SUB 0,1,0
 76:    ST 0,-1(6)
 77:   LDC 0,300(0)
 78:    LD 1,-1(6)
 79:   MUL 0,1,0
 80:   LDC 1,1000(0)
* rescale fixed-point product
 81:   DIV 0,0,1
* store assignment
 82:    ST 0,1(5)
 83:    LD 0,0(5)
 84:    ST 0,-1(6)
 85:    LD 0,1(5)
 86:    LD 1,-1(6)
 87:   ADD 0,1,0
* store assignment
 88:    ST 0,2(5)
* OUTPUT_TEXT_B64 1/1 UHJlY2lvIGJhc2ljbzogJA==
* text output metadata event
 89:   LDA 0,0(0)
 90:    LD 0,0(5)
* OUTPUT_TYPE real
* write output
 91:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 SW1wdWVzdG86ICQ=
* text output metadata event
 92:   LDA 0,0(0)
 93:    LD 0,1(5)
* OUTPUT_TYPE real
* write output
 94:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 UHJlY2lvIHRvdGFsOiAk
* text output metadata event
 95:   LDA 0,0(0)
 96:    LD 0,2(5)
* OUTPUT_TYPE real
* write output
 97:   OUT 0,0,0
 98:  HALT 0,0,0
