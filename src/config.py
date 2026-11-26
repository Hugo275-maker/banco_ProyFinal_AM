"""Configuración común del proyecto: rutas, semilla, ítems, temas y funciones de carga/guardado.

Todos los notebooks importan este módulo con `from src.config import *`
para que usemos exactamente la misma base, la misma semilla y los mismos nombres.
"""
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURAS = ROOT / "reports" / "figuras"

SAV_PATH = RAW / "BASE_SEGMENTACION.sav"
CSV_PATH = RAW / "BASE_SEGMENTACION.csv"  # misma base exportada a CSV (no requiere pyreadstat)

# Archivos que se pasan entre notebooks (contrato del equipo)
BASE_LIMPIA = PROCESSED / "base_limpia.csv"                # Roger  -> Enc + s1_1..s1_47
SCORES_FACTORIALES = PROCESSED / "scores_factoriales.csv"  # Deivis -> Enc + Factor_1..Factor_k
CARGAS_FACTORIALES = PROCESSED / "cargas_factoriales.csv"  # Deivis -> ítem x factor
NOMBRES_FACTORES = PROCESSED / "nombres_factores.csv"      # Deivis -> factor, nombre, items_clave
BASE_SEGMENTADA = PROCESSED / "base_segmentada.csv"        # Ana    -> Enc + scores + SEGMENTO
PERFILES_SEGMENTOS = PROCESSED / "perfiles_segmentos.csv"  # Miguel -> SEGMENTO, nombre, tamaño, rasgos

# ---------------------------------------------------------------------------
# Parámetros comunes
# ---------------------------------------------------------------------------
SEED = 123          # misma semilla que el notebook del profesor
ID = "Enc"          # identificador de la encuesta
ESCALA = (1, 5)     # Likert 1 = totalmente en desacuerdo ... 5 = totalmente de acuerdo
TOP_BOX = 4         # respuesta >= 4 se considera "de acuerdo" (top-2-box)

ITEMS = [f"s1_{i}" for i in range(1, 48)]

ETIQUETAS = {
    "s1_1": "A mayor cantidad de tarjetas más status",
    "s1_2": "A pesar de que me cobren comisiones, prefiero hacer mis pagos por internet",
    "s1_3": "Acostumbro prestar dinero a familiares o amigos",
    "s1_4": "Aspiro a tener tarjetas de crédito exclusivas, que me distingan del resto de clientes del banco",
    "s1_5": "Cuando pido un préstamo estoy pensando en mejorar mi calidad de vida",
    "s1_6": "Cuando pido un préstamo estoy pensando en progreso",
    "s1_7": "El  banco me facilita el pago de servicios sin necesidad de ir a la agencia",
    "s1_8": "El ahorro en una entidad financiera es igual a rentabilidad (crecimiento de mi dinero)",
    "s1_9": "El banco me ayuda a crecer y progresar",
    "s1_10": "Frecuentemente no me alcanza el dinero hasta fin de mes",
    "s1_11": "Hacer transacciones por internet me evita el trajín de tener que hacer colas",
    "s1_12": "Hago un presupuesto mensual de mis gastos",
    "s1_13": "La mayoría de mis compras las pago en efectivo (billetes y monedas)",
    "s1_14": "El ahorro en una entidad financiera es igual a seguridad",
    "s1_15": "La tarjeta de crédito es una preocupación en mi vida",
    "s1_16": "Las tarjetas de crédito son mejores para las ofertas",
    "s1_17": "Las transacciones por internet son seguras",
    "s1_18": "Los préstamos en bancos son muy convenientes y uno no debe temer en solicitarlos",
    "s1_19": "Prefiero guardar mi dinero porque si no me lo gasto.",
    "s1_20": "Me gusta estar informado de los productos que me ofrece el banco",
    "s1_21": "Los préstamos en bancos son un mal necesario, por lo que hay que evitar solicitarlos",
    "s1_22": "Me gustaría retirar dinero sin comisiones en cualquier parte del país",
    "s1_23": "Más importante son las condiciones que te ofrece el banco que el prestigio que tenga",
    "s1_24": "Me es más fácil acercarme a la agencia que usar la banca por internet",
    "s1_25": "Me facilitaría la vida realizar transacciones por teléfono",
    "s1_26": "Me gusta hacer negocios, por eso recurro a los bancos constantemente",
    "s1_27": "Me incomoda tener efectivo en mi billetera",
    "s1_28": "Me preocupa tener mucho efectivo en mi poder",
    "s1_29": "Me gustaría retirar dinero de cualquier cajero sin importar de que banco sea",
    "s1_30": "Mi cuenta de ahorros podría servir de garantía para acceder a préstamos",
    "s1_31": "Muchas veces he usado la tarjeta de crédito para compras innecesarias",
    "s1_32": "Me gustaría que existan más establecimientos que acepten tarjetas como forma de pago",
    "s1_33": "Usar con frecuencia mi tarjeta de crédito me da un plus en el sistema financiero",
    "s1_34": "Prefiero prestarme de familiares o amigos, los bancos son mi última opción",
    "s1_35": "Me gustaría depositar y retirar dinero sin penalidad ni comisiones",
    "s1_36": "Prestarme dinero del banco no es un problema para mí",
    "s1_37": "Quisiera acceder a descuentos u otras promociones por hacer uso de mi tarjeta en diferentes establecimientos",
    "s1_38": "Me gustaría que el banco realmente se preocupe por mí",
    "s1_39": "Retiro dinero frecuentemente de mi tarjeta de crédito",
    "s1_40": "Siento que cada vez uso menos efectivo (billetes y monedas)",
    "s1_41": "Siento que la banca por internet me ha cambiado la vida.",
    "s1_42": "Me gustaría usar más la banca por internet",
    "s1_43": "Siento que los bancos están tratando de acercarse cada vez más a personas como yo",
    "s1_44": "Me gustaría contar con mi CTS como garantía de mis créditos",
    "s1_45": "Sueño con viajar por todo el mundo sin tener que pagar muchos intereses",
    "s1_46": "Uso frecuentemente mi tarjeta de crédito para gastos de entretenimiento",
    "s1_47": "Prefiero las entidades que se enfoquen en la tecnología - plataforma web",
}

# Agrupación temática de los 47 ítems (según el diccionario). Sirve para el EDA,
# para interpretar factores y para redactar los perfiles. (*) = ítem en sentido inverso
# al tema (p. ej. s1_24 prefiere la agencia sobre internet).
TEMAS = {
    "Canales digitales": ["s1_2", "s1_7", "s1_11", "s1_17", "s1_24", "s1_25", "s1_40", "s1_41", "s1_42", "s1_47"],
    "Tarjeta de crédito": ["s1_1", "s1_4", "s1_15", "s1_16", "s1_31", "s1_32", "s1_33", "s1_37", "s1_39", "s1_46"],
    "Préstamos y crédito": ["s1_5", "s1_6", "s1_18", "s1_21", "s1_26", "s1_30", "s1_34", "s1_36", "s1_44"],
    "Ahorro y seguridad": ["s1_8", "s1_14", "s1_19"],
    "Uso de efectivo": ["s1_13", "s1_27", "s1_28"],
    "Comisiones y beneficios": ["s1_22", "s1_29", "s1_35", "s1_45"],
    "Finanzas personales": ["s1_3", "s1_10", "s1_12"],
    "Relación con el banco": ["s1_9", "s1_20", "s1_23", "s1_38", "s1_43"],
}
ITEMS_INVERSOS = ["s1_15", "s1_21", "s1_24", "s1_34"]

TEMA_DE_ITEM = {item: tema for tema, items in TEMAS.items() for item in items}
assert sorted(TEMA_DE_ITEM, key=lambda s: int(s.split("_")[1])) == ITEMS, "Cada ítem debe estar en un solo tema"


# ---------------------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------------------
def _normalizar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [ID if c.lower() == "enc" else c.lower() for c in df.columns]
    return df


def cargar_base(fuente: str = "csv") -> pd.DataFrame:
    """Carga la base original (1,002 encuestas, Enc + 47 ítems).

    fuente="csv" (por defecto) no necesita librerías extra.
    fuente="sav" lee el archivo SPSS original (requiere `pip install pyreadstat`).
    """
    if fuente == "sav":
        df = pd.read_spss(SAV_PATH, convert_categoricals=False)
    else:
        df = pd.read_csv(CSV_PATH)
    df = _normalizar_columnas(df)
    df[ITEMS] = df[ITEMS].astype(int)
    df[ID] = df[ID].astype(int)
    return df[[ID] + ITEMS]


def cargar_base_limpia() -> pd.DataFrame:
    """Base que entrega Roger. Si aún no existe, usa la base original."""
    if BASE_LIMPIA.exists():
        return pd.read_csv(BASE_LIMPIA)
    print("Aviso: aún no existe base_limpia.csv; se usa la base original.")
    return cargar_base()


def guardar_csv(df: pd.DataFrame, ruta: Path) -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta, index=False, encoding="utf-8")
    print(f"Guardado: {ruta.relative_to(ROOT)}  ({df.shape[0]} filas x {df.shape[1]} columnas)")


def guardar_fig(fig, nombre: str, dpi: int = 150) -> None:
    """Guarda una figura en reports/figuras/<nombre>.png (p. ej. '02_screeplot')."""
    FIGURAS.mkdir(parents=True, exist_ok=True)
    ruta = FIGURAS / f"{nombre}.png"
    fig.savefig(ruta, dpi=dpi, bbox_inches="tight")
    print(f"Figura guardada: {ruta.relative_to(ROOT)}")


def etiqueta(item: str, largo: int = 60) -> str:
    """Texto corto de un ítem para gráficos: 's1_11 · Hacer transacciones por internet...'."""
    texto = ETIQUETAS.get(item, item)
    return f"{item} · {texto[:largo]}{'…' if len(texto) > largo else ''}"
