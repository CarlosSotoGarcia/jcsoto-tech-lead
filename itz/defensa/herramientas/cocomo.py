# COCOMO II.2000 Post-Architecture (USC Model Definition Manual v2.1): PM = A * KSLOC^E * prod(EM), E = B + 0.01*sum(SF)
A, B, H_PM = 2.94, 0.91, 152
SF_NOM = 3.72 + 3.04 + 4.24 + 3.29 + 4.68          # PREC, FLEX, RESL, TEAM, PMAT nominales = 18.97
EM_EXPERTO = 0.71 * 0.76 * 0.81 * 0.81 * 0.85 * 0.84 * 0.78   # ACAP, PCAP, PCON, APEX, PLEX, LTEX, TOOL en Very High
ESC = {'nominal': (SF_NOM, 1.0), 'favorable': (0.0, EM_EXPERTO)}  # favorable: factores de escala Extra High (0)
SAL = (22009, 29100)   # MXN brutos al mes: Indeed MX (desarrollador senior, sep-2026) y Payscale (full stack, 2026)
LOOM = {'E1c': (3.657, 113.0, 16.67), 'E3c': (8.304, 283.1, 120.99)}   # KSLOC producción, min de proceso, USD nocionales
FIX = 17.4440   # MXN/USD, FIX del 28-jul-2026 (DOF)
print(f'EM experto = {EM_EXPERTO:.3f}; exponente nominal = {B + 0.01*SF_NOM:.4f}')
for k, (ks, mins, usd) in LOOM.items():
    print(f'== {k}: {ks} KSLOC de producción; Loom {mins} min ({mins/60:.1f} h), {usd} USD ≈ {usd*FIX:,.0f} MXN')
    for nom, (sf, em) in ESC.items():
        pm = A * ks ** (B + 0.01 * sf) * em
        h = pm * H_PM
        print(f'   {nom:9s}: {pm:5.2f} PM = {h:6,.0f} h ≈ {h/40:4.1f} semanas de 40 h; costo {pm*SAL[0]:,.0f}–{pm*SAL[1]:,.0f} MXN; horas persona / horas Loom = {h/(mins/60):,.0f}×')
