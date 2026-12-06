from pathlib import Path
import re
import subprocess
root=Path.cwd()
exe=root/'tmp/audit/reference/TM_reference.exe'
tmroot=root/'IDE/outputs/auditoria_grupo2'
cases={
 'ejercicio_01_promedio':(['24680','10000','8500','9500','7000','5000'], ['24680','8000']),
 'ejercicio_02_temperatura':(['90'], ['62500']),
 'ejercicio_03_impuestos':(['501000'], ['236500','737500']),
 'ejercicio_04_llamadas':(['3','1','2000','2','4000','3','9000'], ['7590','1680','0','9270']),
 'ejercicio_05_vinos':(['2','2025','10000','20000','0','4000','6000','2026','15000','30000','8000','5000','7000'], ['40000','2025','65000','25000','50000','8000','9000','13000','2026','30000']),
}
for name,(values,expected) in cases.items():
    tm=tmroot/f'{name}.tm'
    ref=Path('tmp/audit/reference')/f'{name}.tm'
    ref.write_bytes(tm.read_bytes())
    proc=subprocess.run([str(exe),str(ref.resolve())],input='g\n'+'\n'.join(values)+'\nq\n',text=True,capture_output=True,timeout=30,cwd=ref.parent)
    lines=re.findall(r'OUT instruction prints:\s*(-?\d+)',proc.stdout)
    print(name, 'exit',proc.returncode,'out',lines,'expected',expected)
    if proc.returncode!=0 or lines!=expected:
        raise SystemExit(f'Fallo C en {name}: {proc.stdout} {proc.stderr}')


# Casos de frontera/selectividad del ejercicio 2, en representación fija x1000.
for value, expected in [(80, 60000), (100, 65000), (90, 62500), (0, 40000), (-5, -1)]:
    tm=tmroot/'ejercicio_02_temperatura.tm'
    ref=Path('tmp/audit/reference')/'ejercicio_02_temperatura_case.tm'
    ref.write_bytes(tm.read_bytes())
    proc=subprocess.run([str(exe),str(ref.resolve())],input=f'g\n{value}\nq\n',text=True,capture_output=True,timeout=30,cwd=ref.parent)
    lines=re.findall(r'OUT instruction prints:\s*(-?\d+)',proc.stdout)
    print('temperatura C',value,'exit',proc.returncode,'out',lines,'expected',[expected])
    if proc.returncode!=0 or lines!=[str(expected)]:
        raise SystemExit(f'Fallo C en temperatura {value}: {proc.stdout} {proc.stderr}')
