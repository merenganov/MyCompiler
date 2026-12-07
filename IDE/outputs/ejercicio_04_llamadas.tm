* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBjYW50aWRhZCBkZSBsbGFtYWRhczog
* text output metadata event
  2:   LDA 0,0(0)
* read input
  3:    IN 0,0,0
* store input
  4:    ST 0,0(5)
  5:   LDC 0,1(0)
* store assignment
  6:    ST 0,1(5)
  7:   LDC 0,0(0)
* store assignment
  8:    ST 0,3(5)
  9:   LDC 0,0(0)
* store assignment
 10:    ST 0,6(5)
 11:    LD 0,1(5)
 12:    ST 0,-1(6)
 13:    LD 0,0(5)
 14:    LD 1,-1(6)
 15:   SUB 0,1,0
 16:   JLE 0,2(7)
 17:   LDC 0,0(0)
 18:   LDA 7,1(7)
 19:   LDC 0,1(0)
* while false
 20:   JEQ 0,135(7)
* OUTPUT_TEXT_B64 1/1 LS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0t
* text output metadata event
 21:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 TnVtZXJvIGRlIGxsYW1hZGE6IA==
* text output metadata event
 22:   LDA 0,0(0)
 23:    LD 0,1(5)
* write output
 24:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 MS4gSW50ZXJuYWNpb25hbFxu
* text output metadata event
 25:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 Mi4gTmFjaW9uYWxcbg==
* text output metadata event
 26:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 My4gTG9jYWxcbg==
* text output metadata event
 27:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 U2VsZWNjaW9uZSBlbCB0aXBvIGRlIGxsYW1hZGE6IA==
* text output metadata event
 28:   LDA 0,0(0)
* read input
 29:    IN 0,0,0
* store input
 30:    ST 0,2(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsYSBkdXJhY2lvbiBlbiBtaW51dG9zOiA=
* text output metadata event
 31:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 32:    IN 0,0,0
* store input
 33:    ST 0,4(5)
 34:   LDC 0,0(0)
* store assignment
 35:    ST 0,5(5)
 36:    LD 0,2(5)
 37:    ST 0,-1(6)
 38:   LDC 0,1(0)
 39:    LD 1,-1(6)
 40:   SUB 0,1,0
 41:   JEQ 0,2(7)
 42:   LDC 0,0(0)
 43:   LDA 7,1(7)
 44:   LDC 0,1(0)
* if false
 45:   JEQ 0,30(7)
 46:    LD 0,4(5)
 47:    ST 0,-1(6)
 48:   LDC 0,3000(0)
 49:    LD 1,-1(6)
 50:   SUB 0,1,0
 51:   JLE 0,2(7)
 52:   LDC 0,0(0)
 53:   LDA 7,1(7)
 54:   LDC 0,1(0)
* if false
 55:   JEQ 0,3(7)
 56:   LDC 0,7590(0)
* store assignment
 57:    ST 0,5(5)
* end if
 58:   LDA 7,16(7)
 59:   LDC 0,7590(0)
 60:    ST 0,-1(6)
 61:    LD 0,4(5)
 62:    ST 0,-2(6)
 63:   LDC 0,3000(0)
 64:    LD 1,-2(6)
 65:   SUB 0,1,0
 66:    ST 0,-2(6)
 67:   LDC 0,3030(0)
 68:    LD 1,-2(6)
 69:   MUL 0,1,0
 70:   LDC 1,1000(0)
* rescale fixed-point product
 71:   DIV 0,0,1
 72:    LD 1,-1(6)
 73:   ADD 0,1,0
* store assignment
 74:    ST 0,5(5)
* end if
 75:   LDA 7,66(7)
 76:    LD 0,2(5)
 77:    ST 0,-1(6)
 78:   LDC 0,2(0)
 79:    LD 1,-1(6)
 80:   SUB 0,1,0
 81:   JEQ 0,2(7)
 82:   LDC 0,0(0)
 83:   LDA 7,1(7)
 84:   LDC 0,1(0)
* if false
 85:   JEQ 0,30(7)
 86:    LD 0,4(5)
 87:    ST 0,-1(6)
 88:   LDC 0,3000(0)
 89:    LD 1,-1(6)
 90:   SUB 0,1,0
 91:   JLE 0,2(7)
 92:   LDC 0,0(0)
 93:   LDA 7,1(7)
 94:   LDC 0,1(0)
* if false
 95:   JEQ 0,3(7)
 96:   LDC 0,1200(0)
* store assignment
 97:    ST 0,5(5)
* end if
 98:   LDA 7,16(7)
 99:   LDC 0,1200(0)
100:    ST 0,-1(6)
101:    LD 0,4(5)
102:    ST 0,-2(6)
103:   LDC 0,3000(0)
104:    LD 1,-2(6)
105:   SUB 0,1,0
106:    ST 0,-2(6)
107:   LDC 0,480(0)
108:    LD 1,-2(6)
109:   MUL 0,1,0
110:   LDC 1,1000(0)
* rescale fixed-point product
111:   DIV 0,0,1
112:    LD 1,-1(6)
113:   ADD 0,1,0
* store assignment
114:    ST 0,5(5)
* end if
115:   LDA 7,26(7)
116:    LD 0,2(5)
117:    ST 0,-1(6)
118:   LDC 0,3(0)
119:    LD 1,-1(6)
120:   SUB 0,1,0
121:   JEQ 0,2(7)
122:   LDC 0,0(0)
123:   LDA 7,1(7)
124:   LDC 0,1(0)
* if false
125:   JEQ 0,16(7)
126:    LD 0,3(5)
127:   LDC 1,1(0)
128:   ADD 0,0,1
129:    ST 0,3(5)
130:    LD 0,3(5)
131:    ST 0,-1(6)
132:   LDC 0,50(0)
133:    LD 1,-1(6)
134:   SUB 0,1,0
135:   JGT 0,2(7)
136:   LDC 0,0(0)
137:   LDA 7,1(7)
138:   LDC 0,1(0)
* if false
139:   JEQ 0,2(7)
140:   LDC 0,600(0)
* store assignment
141:    ST 0,5(5)
142:    LD 0,6(5)
143:    ST 0,-1(6)
144:    LD 0,5(5)
145:    LD 1,-1(6)
146:   ADD 0,1,0
* store assignment
147:    ST 0,6(5)
* OUTPUT_TEXT_B64 1/1 Q29zdG8gZGUgbGEgbGxhbWFkYTogJA==
* text output metadata event
148:   LDA 0,0(0)
149:    LD 0,5(5)
* OUTPUT_TYPE real
* write output
150:   OUT 0,0,0
151:    LD 0,1(5)
152:   LDC 1,1(0)
153:   ADD 0,0,1
154:    ST 0,1(5)
* repeat while
155:   LDA 7,-145(7)
* OUTPUT_TEXT_B64 1/1 LS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0t
* text output metadata event
156:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 UkVTVU1FTiBERSBMTEFNQURBUw==
* text output metadata event
157:   LDA 0,0(0)
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGxhbWFkYXMgcHJvY2VzYWRhczog
* text output metadata event
158:   LDA 0,0(0)
159:    LD 0,0(5)
* write output
160:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 Q2FudGlkYWQgZGUgbGxhbWFkYXMgbG9jYWxlczog
* text output metadata event
161:   LDA 0,0(0)
162:    LD 0,3(5)
* write output
163:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgYSBwYWdhcjogJA==
* text output metadata event
164:   LDA 0,0(0)
165:    LD 0,6(5)
* OUTPUT_TYPE real
* write output
166:   OUT 0,0,0
167:  HALT 0,0,0
