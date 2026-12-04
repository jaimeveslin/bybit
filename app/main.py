"""Tienda pública «Capibara Market»: app totalmente aparte de Mi Panel, solo lectura, SIN login,
SIN base de datos y SIN ningún archivo compartido con el panel (imágenes, CSS y JS son propios, dentro
de esta misma carpeta). Expuesta a internet por Cloudflare Tunnel sobre capibaramarket.com."""
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Capibara Market", docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory="/srv/app/static"), name="static")
templates = Jinja2Templates(directory="/srv/app/templates")

PRODUCTOS = [
    {"id": 1, "cat": "skin", "img": "p01_2.jpg", "imgs_extra": ["p01_retinol_b3.jpg", "p01_3.webp"], "marca": "La Roche-Posay", "nombre": "Retinol B3 Sérum", "tags": "30 ml · Antiarrugas · Regenerante",
     "desc": "Concentrado con retinol puro de liberación gradual + vitamina B3. Reduce arrugas profundas y renueva la textura.", "uso": "Noche", "precio": 179000},
    {"id": 2, "cat": "skin", "img": "p02_2.jpg", "imgs_extra": ["p02_mela_b3.jpg", "p02_3.jpg"], "marca": "La Roche-Posay", "nombre": "Mela B3 Sérum", "tags": "30 ml · Anti-manchas intensivo",
     "desc": "Con Melasyl™ y 10% de niacinamida. Trabaja sobre manchas oscuras persistentes y ayuda a prevenir que reaparezcan.", "uso": "Día y noche", "precio": 179000},
    {"id": 3, "cat": "skin", "img": "p03_2.jpg", "imgs_extra": ["p03_vitamin_c12.jpg", "p03_3.jpg"], "marca": "La Roche-Posay", "nombre": "Pure Vitamin C12 Sérum", "tags": "30 ml · Luminosidad · Antioxidante",
     "desc": "Vitamina C pura con Neurosensine. Devuelve el brillo a la piel apagada y protege frente a los radicales libres.", "uso": "Mañana", "precio": 159900},
    {"id": 4, "cat": "skin", "img": "p04_2.jpg", "imgs_extra": ["p04_green_plum_cleanser.jpg", "p04_3.jpg"], "marca": "Beauty of Joseon", "nombre": "Green Plum Refreshing Cleanser", "tags": "Limpiador · Limpieza suave",
     "desc": "Limpiador facial en gel con ciruela verde. Limpia a profundidad sin resecar.", "uso": "Día y noche", "precio": 59000},
    {"id": 5, "cat": "skin", "img": "p05_2.jpg", "imgs_extra": ["p05_cosrx_vitaminc13.jpg"], "marca": "CosRx", "nombre": "The Vitamin C 13 Serum", "tags": "20 ml · Tono uniforme · Hidratación",
     "desc": "13% de vitamina C, súper vitamina E y ácido hialurónico. Mejora la condición general de la piel.", "uso": "Mañana", "precio": 99000},
    {"id": 6, "cat": "skin", "img": "p06_2.jpg", "imgs_extra": ["p06_hyalu_b5.jpg", "p06_3.jpg"], "marca": "La Roche-Posay", "nombre": "Hyalu B5 Sérum", "tags": "30 ml · Rellenador · Reparador",
     "desc": "Ácido hialurónico puro, vitamina B5 y madecassoside. Hidrata y repara la barrera cutánea.", "uso": "Día y noche", "precio": 169000},
    {"id": 7, "cat": "skin", "img": "p07_2.jpg", "imgs_extra": ["p07_medicube_pdrn.jpg", "p07_3.jpg"], "marca": "Medicube", "nombre": "PDRN Collagen Glow Jelly Serum", "tags": "30 ml · Efecto glow · Colágeno",
     "desc": "PDRN (Sodium DNA) y 65,3% de agua de colágeno. Aporta jugosidad, firmeza y un acabado luminoso.", "uso": "Día y noche", "precio": 99000},
    {"id": 8, "cat": "skin", "img": "p08_2.jpg", "imgs_extra": ["p08_bha_pore_zero_exfoliator.jpg"], "marca": "Be The Skin", "nombre": "BHA+ Pore Zero 30 Second Exfoliator", "tags": "100 g · Exfoliante · Poros",
     "desc": "1% de Willow-BHA. En solo 30 segundos limpia poros, retira células muertas y calma la piel.", "uso": "2-3 veces por semana", "precio": 79000},
    {"id": 9, "cat": "skin", "img": "p09_2.jpg", "imgs_extra": ["p09_bha_pore_zero_toner.jpg"], "marca": "Be The Skin", "nombre": "BHA+ Pore Zero Toner", "tags": "150 ml · Tónico · Control de poros",
     "desc": "85% de Willow-BHA. Minimiza poros, controla el sebo y retira células muertas. Sin fragancia.", "uso": "Día y noche", "precio": 79000},
    {"id": 10, "cat": "skin", "img": "p10_2.jpg", "imgs_extra": ["p10_innisfree_greentea.jpg", "p10_3.jpg"], "marca": "Innisfree", "nombre": "Green Tea Enzyme Vitamin C Brightening Cream", "tags": "50 ml · Iluminadora",
     "desc": "Té verde, enzimas y vitamina C. Ilumina, unifica el tono y deja la piel suave e hidratada.", "uso": "Día y noche", "precio": 99000},
    {"id": 11, "cat": "polos", "img": "p11_nautica_verde.webp", "imgs_extra": [], "marca": "Nautica", "nombre": "Polo Nautica Verde Oliva", "tags": "Talla M · 100% algodón · Interlock",
     "desc": "Polo de algodón interlock con cuello clásico y logo de vela bordado en el pecho.", "uso": "Casual", "precio": 129000},
    {"id": 12, "cat": "polos", "img": "p12_tommy_vino.webp", "imgs_extra": [], "marca": "Tommy Hilfiger", "nombre": "Polo Tommy Hilfiger Vino Tinto", "tags": "Talla S · Cuello con rayas",
     "desc": "Polo color vino tinto con cuello de rayas blancas y la bandera Tommy bordada en el pecho.", "uso": "Casual", "precio": 159000},
    {"id": 13, "cat": "polos", "img": "p13_tommy_verde.webp", "imgs_extra": [], "marca": "Tommy Hilfiger", "nombre": "Polo Tommy Hilfiger Verde Oscuro", "tags": "Talla L · Cuello con rayas",
     "desc": "Polo verde oscuro con cuello de rayas blancas y la bandera Tommy bordada en el pecho.", "uso": "Casual", "precio": 159000},
    {"id": 14, "cat": "polos", "img": "p14_nautica_gris.webp", "imgs_extra": [], "marca": "Nautica", "nombre": "Polo Nautica Gris Azulado", "tags": "Talla M · 100% algodón · Interlock",
     "desc": "Polo de algodón interlock en gris azulado, con logo de vela bordado en el pecho.", "uso": "Casual", "precio": 129000},
    {"id": 15, "cat": "polos", "img": "p15_nautica_rojo.webp", "imgs_extra": [], "marca": "Nautica", "nombre": "Polo Nautica Rojo", "tags": "Talla M · 100% algodón · Interlock",
     "desc": "Polo de algodón interlock en rojo intenso, con logo de vela bordado en el pecho.", "uso": "Casual", "precio": 129000},
    {"id": 16, "cat": "polos", "img": "p16_calvin_negro.webp", "imgs_extra": [], "marca": "Calvin Klein", "nombre": "Polo Calvin Klein Negro", "tags": "Talla L · Classic Fit · Secado rápido",
     "desc": "Polo negro de corte clásico con cuello de rayas blancas y grises, tecnología de secado rápido y logo CK bordado en el pecho.", "uso": "Casual", "precio": 149000},
    {"id": 17, "cat": "polos", "img": "p17_michael_kors_negro.webp", "imgs_extra": [], "marca": "Michael Kors", "nombre": "Polo Michael Kors Negro", "tags": "Talla M · Cuello con rayas",
     "desc": "Polo negro con cuello de rayas blancas y logo MK bordado en blanco en el pecho.", "uso": "Casual", "precio": 159000},
]

CATEGORIAS = [
    {"id": "polos", "titulo": "Polos"},
    {"id": "skin", "titulo": "Skin Care"},
]

MARCAS = [
    {"nombre": "La Roche-Posay", "pais": "Francia", "desc": "Laboratorio dermatológico fundado en 1975, recomendado por dermatólogos en más de 90 países. Sus fórmulas usan el agua termal propia de La Roche-Posay y pasan control dermatológico."},
    {"nombre": "CosRX", "pais": "Corea del Sur", "desc": "Una de las marcas que popularizó el minimalismo coreano en el cuidado de la piel: fórmulas con pocos ingredientes activos, en concentraciones claras y bien respaldadas."},
    {"nombre": "Beauty of Joseon", "pais": "Corea del Sur", "desc": "Combina ingredientes de la medicina tradicional coreana (hanbang) con dermocosmética moderna. Una de las marcas K-beauty más reconocidas internacionalmente en los últimos años."},
    {"nombre": "Medicube", "pais": "Corea del Sur", "desc": "Marca de dermocosmética fundada por una clínica dermatológica coreana; conocida por sus sérums y dispositivos de cuidado facial de alta demanda."},
    {"nombre": "Be The Skin", "pais": "Corea del Sur", "desc": "Especializada en el cuidado de poros y exfoliación suave, con fórmulas simples enfocadas en un solo ingrediente activo por producto."},
    {"nombre": "Nautica", "pais": "Estados Unidos", "desc": "Marca estadounidense de ropa de inspiración náutica, fundada en 1983. Conocida por sus polos y su logo de vela."},
    {"nombre": "Tommy Hilfiger", "pais": "Estados Unidos", "desc": "Marca estadounidense fundada en 1985, reconocida por su estilo clásico americano y su bandera roja, blanca y azul."},
    {"nombre": "Calvin Klein", "pais": "Estados Unidos", "desc": "Marca estadounidense de moda fundada en 1968, reconocida por su estilo minimalista y moderno."},
    {"nombre": "Michael Kors", "pais": "Estados Unidos", "desc": "Marca estadounidense de moda fundada en 1981, conocida por su estilo elegante y su logo MK."},
    {"nombre": "Innisfree", "pais": "Corea del Sur", "desc": "Marca del grupo AmorePacific (uno de los grupos de belleza más grandes de Asia), reconocida mundialmente por usar ingredientes naturales de la isla de Jeju."},
]


@app.get("/healthz", include_in_schema=False)
def healthz():
    return {"ok": True}


@app.get("/", response_class=HTMLResponse)
def pagina(request: Request):
    return templates.TemplateResponse(request, "index.html", {})


@app.get("/api/productos")
def productos():
    return {"categorias": CATEGORIAS, "productos": PRODUCTOS, "marcas": MARCAS}
