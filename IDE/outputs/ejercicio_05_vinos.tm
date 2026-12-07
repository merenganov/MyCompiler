* Tiny Machine code generated from validated AST
* initialize temporary memory pointer
  0:    LD 6,0(0)
* reserve TM memory location zero
  1:    ST 0,0(0)
  2:   LDC 0,2026(0)
* store assignment
  3:    ST 0,3(5)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBlbCBudW1lcm8gZGUgbG9zIHVsdGltb3MgYW5pb3MgYSBldmFsdWFyOiA=
* text output metadata event
  4:   LDA 0,0(0)
* read input
  5:    IN 0,0,0
* store input
  6:    ST 0,0(5)
  7:    LD 0,3(5)
  8:    ST 0,-1(6)
  9:    LD 0,0(5)
 10:    LD 1,-1(6)
 11:   SUB 0,1,0
 12:    ST 0,-1(6)
 13:   LDC 0,1(0)
 14:    LD 1,-1(6)
 15:   ADD 0,1,0
* store assignment
 16:    ST 0,2(5)
 17:   LDC 0,0(0)
* store assignment
 18:    ST 0,1(5)
 19:   LDC 0,0(0)
* store assignment
 20:    ST 0,5(5)
 21:   LDC 0,0(0)
* store assignment
 22:    ST 0,11(5)
 23:   LDC 0,0(0)
* store assignment
 24:    ST 0,12(5)
 25:   LDC 0,0(0)
* store assignment
 26:    ST 0,13(5)
 27:   LDC 0,0(0)
* store assignment
 28:    ST 0,14(5)
 29:   LDC 0,0(0)
* store assignment
 30:    ST 0,15(5)
 31:   LDC 0,1000(0)
 32:    ST 0,-1(6)
 33:   LDC 0,0(0)
 34:    LD 1,-1(6)
 35:   SUB 0,0,1
* store assignment
 36:    ST 0,17(5)
 37:   LDC 0,0(0)
* store assignment
 38:    ST 0,4(5)
 39:    LD 0,1(5)
 40:    ST 0,-1(6)
 41:    LD 0,0(5)
 42:    LD 1,-1(6)
 43:   SUB 0,1,0
 44:   JLT 0,2(7)
 45:   LDC 0,0(0)
 46:   LDA 7,1(7)
 47:   LDC 0,1(0)
* while false
 48:   JEQ 0,112(7)
* OUTPUT_TEXT_B64 1/1 SW5ncmVzZSBsb3MgZGF0b3MgZGUgcHJvZHVjY2lvbiBkZWwgYW5pbzog
* text output metadata event
 49:   LDA 0,0(0)
 50:    LD 0,2(5)
* write output
 51:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 TGl0cm9zIHByb2R1Y2lkb3MgZGVsIHZpbm8gdGlwbyAxOiA=
* text output metadata event
 52:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 53:    IN 0,0,0
* store input
 54:    ST 0,6(5)
* OUTPUT_TEXT_B64 1/1 TGl0cm9zIHByb2R1Y2lkb3MgZGVsIHZpbm8gdGlwbyAyOiA=
* text output metadata event
 55:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 56:    IN 0,0,0
* store input
 57:    ST 0,7(5)
* OUTPUT_TEXT_B64 1/1 TGl0cm9zIHByb2R1Y2lkb3MgZGVsIHZpbm8gdGlwbyAzOiA=
* text output metadata event
 58:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 59:    IN 0,0,0
* store input
 60:    ST 0,8(5)
* OUTPUT_TEXT_B64 1/1 TGl0cm9zIHByb2R1Y2lkb3MgZGVsIHZpbm8gdGlwbyA0OiA=
* text output metadata event
 61:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 62:    IN 0,0,0
* store input
 63:    ST 0,9(5)
* OUTPUT_TEXT_B64 1/1 TGl0cm9zIHByb2R1Y2lkb3MgZGVsIHZpbm8gdGlwbyA1OiA=
* text output metadata event
 64:   LDA 0,0(0)
* INPUT_TYPE real
* read input
 65:    IN 0,0,0
* store input
 66:    ST 0,10(5)
 67:    LD 0,6(5)
 68:    ST 0,-1(6)
 69:    LD 0,7(5)
 70:    LD 1,-1(6)
 71:   ADD 0,1,0
 72:    ST 0,-1(6)
 73:    LD 0,8(5)
 74:    LD 1,-1(6)
 75:   ADD 0,1,0
 76:    ST 0,-1(6)
 77:    LD 0,9(5)
 78:    LD 1,-1(6)
 79:   ADD 0,1,0
 80:    ST 0,-1(6)
 81:    LD 0,10(5)
 82:    LD 1,-1(6)
 83:   ADD 0,1,0
* store assignment
 84:    ST 0,16(5)
* OUTPUT_TEXT_B64 1/1 UHJvZHVjY2lvbiB0b3RhbCBkZWwgYW5pbzog
* text output metadata event
 85:   LDA 0,0(0)
 86:    LD 0,2(5)
* write output
 87:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIHByb2R1Y2lkb3M6IA==
* text output metadata event
 88:   LDA 0,0(0)
 89:    LD 0,16(5)
* OUTPUT_TYPE real
* write output
 90:   OUT 0,0,0
 91:    LD 0,11(5)
 92:    ST 0,-1(6)
 93:    LD 0,6(5)
 94:    LD 1,-1(6)
 95:   ADD 0,1,0
* store assignment
 96:    ST 0,11(5)
 97:    LD 0,12(5)
 98:    ST 0,-1(6)
 99:    LD 0,7(5)
100:    LD 1,-1(6)
101:   ADD 0,1,0
* store assignment
102:    ST 0,12(5)
103:    LD 0,13(5)
104:    ST 0,-1(6)
105:    LD 0,8(5)
106:    LD 1,-1(6)
107:   ADD 0,1,0
* store assignment
108:    ST 0,13(5)
109:    LD 0,14(5)
110:    ST 0,-1(6)
111:    LD 0,9(5)
112:    LD 1,-1(6)
113:   ADD 0,1,0
* store assignment
114:    ST 0,14(5)
115:    LD 0,15(5)
116:    ST 0,-1(6)
117:    LD 0,10(5)
118:    LD 1,-1(6)
119:   ADD 0,1,0
* store assignment
120:    ST 0,15(5)
121:    LD 0,7(5)
122:    ST 0,-1(6)
123:    LD 0,17(5)
124:    LD 1,-1(6)
125:   SUB 0,1,0
126:   JGT 0,2(7)
127:   LDC 0,0(0)
128:   LDA 7,1(7)
129:   LDC 0,1(0)
* if false
130:   JEQ 0,4(7)
131:    LD 0,7(5)
* store assignment
132:    ST 0,17(5)
133:    LD 0,2(5)
* store assignment
134:    ST 0,4(5)
135:    LD 0,8(5)
136:    ST 0,-1(6)
137:   LDC 0,0(0)
138:    LD 1,-1(6)
139:   SUB 0,1,0
140:   JEQ 0,2(7)
141:   LDC 0,0(0)
142:   LDA 7,1(7)
143:   LDC 0,1(0)
* if false
144:   JEQ 0,7(7)
* OUTPUT_TEXT_B64 1/1 QW5pbyBzaW4gcHJvZHVjY2lvbiBkZSB2aW5vIHRpcG8gMzog
* text output metadata event
145:   LDA 0,0(0)
146:    LD 0,2(5)
* write output
147:   OUT 0,0,0
148:    LD 0,5(5)
149:   LDC 1,1(0)
150:   ADD 0,0,1
151:    ST 0,5(5)
152:    LD 0,2(5)
153:   LDC 1,1(0)
154:   ADD 0,0,1
155:    ST 0,2(5)
156:    LD 0,1(5)
157:   LDC 1,1(0)
158:   ADD 0,0,1
159:    ST 0,1(5)
* repeat while
160:   LDA 7,-122(7)
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIGRlbCB2aW5vIHRpcG8gMTog
* text output metadata event
161:   LDA 0,0(0)
162:    LD 0,11(5)
* OUTPUT_TYPE real
* write output
163:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIGRlbCB2aW5vIHRpcG8gMjog
* text output metadata event
164:   LDA 0,0(0)
165:    LD 0,12(5)
* OUTPUT_TYPE real
* write output
166:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIGRlbCB2aW5vIHRpcG8gMzog
* text output metadata event
167:   LDA 0,0(0)
168:    LD 0,13(5)
* OUTPUT_TYPE real
* write output
169:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIGRlbCB2aW5vIHRpcG8gNDog
* text output metadata event
170:   LDA 0,0(0)
171:    LD 0,14(5)
* OUTPUT_TYPE real
* write output
172:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 VG90YWwgZGUgbGl0cm9zIGRlbCB2aW5vIHRpcG8gNTog
* text output metadata event
173:   LDA 0,0(0)
174:    LD 0,15(5)
* OUTPUT_TYPE real
* write output
175:   OUT 0,0,0
176:    LD 0,0(5)
177:    ST 0,-1(6)
178:   LDC 0,0(0)
179:    LD 1,-1(6)
180:   SUB 0,1,0
181:   JGT 0,2(7)
182:   LDC 0,0(0)
183:   LDA 7,1(7)
184:   LDC 0,1(0)
* if false
185:   JEQ 0,22(7)
* OUTPUT_TEXT_B64 1/1 QW5pbyBjb24gbWF5b3IgcHJvZHVjY2lvbiBkZSB2aW5vIHRpcG8gMjog
* text output metadata event
186:   LDA 0,0(0)
187:    LD 0,4(5)
* write output
188:   OUT 0,0,0
* OUTPUT_TEXT_B64 1/1 Q2FudGlkYWQgbWF4aW1hIGRlIGxpdHJvcyBkZWwgdmlubyB0aXBvIDI6IA==
* text output metadata event
189:   LDA 0,0(0)
190:    LD 0,17(5)
* OUTPUT_TYPE real
* write output
191:   OUT 0,0,0
192:    LD 0,5(5)
193:    ST 0,-1(6)
194:   LDC 0,0(0)
195:    LD 1,-1(6)
196:   SUB 0,1,0
197:   JEQ 0,2(7)
198:   LDC 0,0(0)
199:   LDA 7,1(7)
200:   LDC 0,1(0)
* if false
201:   JEQ 0,2(7)
* OUTPUT_TEXT_B64 1/1 VG9kb3MgbG9zIGFuaW9zIHR1dmllcm9uIHByb2R1Y2Npb24gZGUgdmlubyB0aXBvIDMu
* text output metadata event
202:   LDA 0,0(0)
* end if
203:   LDA 7,3(7)
* OUTPUT_TEXT_B64 1/1 Q2FudGlkYWQgZGUgYW5pb3Mgc2luIHByb2R1Y2Npb24gZGUgdmlubyB0aXBvIDM6IA==
* text output metadata event
204:   LDA 0,0(0)
205:    LD 0,5(5)
* write output
206:   OUT 0,0,0
* end if
207:   LDA 7,1(7)
* OUTPUT_TEXT_B64 1/1 Tm8gc2UgcmVnaXN0cmFyb24gYW5pb3MgZGUgcHJvZHVjY2lvbi4=
* text output metadata event
208:   LDA 0,0(0)
209:  HALT 0,0,0
