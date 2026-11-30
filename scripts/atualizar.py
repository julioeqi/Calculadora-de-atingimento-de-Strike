import os
import pandas as pd
import yfinance as yf

TICKERS = ["ABCB4", "AGRO3", "ALLD3", "ALOS3", "ALPA3", "ALPA4", "ALPK3",
    "ALUP11", "AMOB3", "ANIM3", "ARML3", "ASAI3", "AUAU3", "AURE3",
    "AVLL3", "AXIA3", "AXIA7", "AZUL3", "AZZA3", "B3SA3", "BBAS3",
    "BBDC3", "BBDC4", "BBSE3", "BEEF3", "BIOM3", "BLAU3", "BMEB3",
    "BMEB4", "BMGB4", "BMOB3", "BPAC11", "BRAP3", "BRAP4", "BRAV3",
    "BRBI11", "BRSR3", "BRSR6", "BRST3", "CAML3", "CASH3", "CBAV3",
    "CEAB3", "CEDO4", "CLSC4", "CMIG3", "CMIG4", "CMIN3", "COGN3",
    "CPFE3", "CPLE3", "CSAN3", "CSED3", "CSMG3", "CSUD3", "CURY3",
    "CVCB3", "CXSE3", "CYRE3", "CYRE4", "DASA3", "DESK3", "DEXP3",
    "DEXP4", "DIRR3", "DMVF3", "DOTZ3", "DXCO3", "ECOM3", "ECOR3",
    "EGIE3", "EMBJ3", "ENEV3", "ENGI11", "EQTL3", "ESPA3", "ETER3",
    "EUCA3", "EUCA4", "EVEN3", "EZTC3", "FESA3", "FESA4", "FHER3",
    "FIQE3", "FLRY3", "FRAS3", "GGBR3", "GGBR4", "GGPS3", "GMAT3",
    "GOAU3", "GOAU4", "GRND3", "HAPV3", "HBRE3", "HBSA3", "HYPE3",
    "IFCM3", "IGTI11", "INTB3", "IRBR3", "ISAE3", "ISAE4", "ITSA3",
    "ITSA4", "ITUB3", "ITUB4", "JALL3", "JHSF3", "JSLG3", "KEPL3",
    "KLBN11", "LAND3", "LAVV3", "LEVE3", "LJQQ3", "LOGG3", "LOGN3",
    "LPSB3", "LREN3", "LWSA3", "MATD3", "MBRF3", "MDIA3", "MDNE3",
    "MELK3", "MGLU3", "MILS3", "MLAS3", "MOTV3", "MOVI3", "MRVE3",
    "MTRE3", "MULT3", "MYPK3", "NATU3", "OFSA3", "OPCT3", "ORVR3",
    "PASS3", "PDGR3", "PDTC3", "PETR3", "PETR4", "PFRM3", "PGMN3",
    "PINE3", "PINE4", "PLPL3", "PNVL3", "POMO3", "POMO4", "POSI3",
    "PRIO3", "PRNR3", "PSSA3", "PTBL3", "QUAL3", "RADL3", "RAIL3",
    "RANI3", "RAPT4", "RDOR3", "RECV3", "RENT3", "RENT4", "RIAA3",
    "ROMI3", "SAPR11", "SAUD3", "SBFG3", "SBSP3", "SCAR3", "SEER3",
    "SIMH3", "SLCE3", "SMFT3", "SMTO3", "SOJA3", "SUZB3", "SYNE3",
    "TAEE11", "TASA3", "TASA4", "TECN3", "TEND3", "TFCO4", "TGMA3",
    "TIMS3", "TOTS3", "TPIS3", "TRIS3", "TTEN3", "TUPY3", "UCAS3",
    "UGPA3", "USIM3", "USIM5", "VALE3", "VAMO3", "VBBR3", "VITT3",
    "VIVA3", "VIVR3", "VLID3", "VSTE3", "VTRU3", "VULC3", "WDCN3",
    "WEGE3", "WEST3", "WIZC3", "YDUQ3"]
INICIO = "2000-01-01"

os.makedirs("data", exist_ok=True)

for ticker in TICKERS:
    df = yf.download(f"{ticker}.SA", start=INICIO, auto_adjust=False, progress=False)

    if df.empty:
        print(f"Sem dados para {ticker}")
        continue

    # Achata MultiIndex colocando o nível que contém 'Close' como coluna principal
    if isinstance(df.columns, pd.MultiIndex):
        if "Close" in df.columns.get_level_values(0):
            df.columns = df.columns.get_level_values(0)
        elif "Close" in df.columns.get_level_values(1):
            df.columns = df.columns.get_level_values(1)

    # Mostra uma amostra para você conferir High vs Close no terminal
    print(df[["High", "Close"]].tail(3))

    saida = df[["Close"]].dropna().rename(columns={"Close": "fechamento"})
    saida.index = pd.to_datetime(saida.index).strftime("%Y-%m-%d")
    saida.index.name = "data"
    saida.to_csv(f"data/{ticker}.csv")
    print(f"Salvo {ticker}: {len(saida)} linhas")
