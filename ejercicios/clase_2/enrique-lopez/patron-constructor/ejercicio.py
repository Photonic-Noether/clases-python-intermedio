# utilizar el patron constructor para crear informes de email (html)
# los informes tienen asunto, adjuntos, lista de enviados, lista de cc, lista de cco, 
# titulo, una introducción opcional, unos párrafos que pueden ser variables, 
# una despedida, y una firma, en la firma puede haber un numero de teléfono opcional

from dataclasses import dataclass


@dataclass
class Firma:
    nombre: str
    telefono: str | None

class CFirma:
    def __init__(self):
        self.nombre = None
        self.telefono = None

    def crear_nombre(self, nombre):
        self.nombre = nombre
        return self

    def crear_telefono(self, telefono):
        self.telefono = telefono
        return self

    def maquetar(self):
        if not self.nombre:
            raise ValueError("La firma necesita un nombre")
        
        return Firma(
            self.nombre,
            self.telefono
        )


@dataclass
class Mail:
    destinatarios: list
    cc: list
    cco: list
    asunto: str | None
    adjuntos: list
    titulo: str
    introduccion: str | None
    cuerpo: list
    despedida: str
    firma: Firma

    def html(self) -> str:
        html = f"<h1>{self.titulo}</h1>\n"
        if self.introduccion:
            html += f"<p>{self.introduccion}</p>\n"
        for parrafo in self.cuerpo:
            html += f"<p>{parrafo}</p>\n"
        html += "<p>\n"
        html += f"    {self.despedida}\n"
        html += "    <br/>\n"
        html += f"    {self.firma.nombre}\n"
        if self.firma.telefono:
            html += "    <br/>\n"
            html += f"    Teléfono: {self.firma.telefono}\n"
        html += "</p>"
        return html

class CMail:
    def __init__(self):
        self.destinatarios = []
        self.cc = []
        self.cco = []
        self.asunto = None
        self.adjuntos = []
        self.titulo = None
        self.introduccion = None
        self.cuerpo = []
        self.despedida = None
        self.firma = None

    def anadir_destinatarios(self, destinatarios):
        self.destinatarios = destinatarios
        return self

    def anadir_cc(self, cc):
        self.cc = cc
        return self

    def anadir_cco(self, cco):
        self.cco = cco
        return self

    def anadir_asunto(self, asunto):
        self.asunto = asunto
        return self

    def anadir_adjuntos(self, adjuntos):
        self.adjuntos = adjuntos
        return self

    def anadir_titulo(self, titulo):
        self.titulo = titulo
        return self

    def anadir_introduccion(self, introduccion):
        self.introduccion = introduccion
        return self

    def anadir_cuerpo(self, cuerpo):
        self.cuerpo = cuerpo
        return self

    def anadir_despedida(self, despedida):
        self.despedida = despedida
        return self

    def anadir_firma(self, firma):
        self.firma = firma
        return self

    def maquetar(self):
        if len(self.destinatarios) == 0:
            raise ValueError("El correo necesita destinatarios como mínimo")

        return Mail(
            self.destinatarios,
            self.cc,
            self.cco,
            self.asunto,
            self.adjuntos,
            self.titulo,
            self.introduccion,
            self.cuerpo,
            self.despedida,
            self.firma
        )
    
destinatarios = "enrique@lopez.com"
asunto = "Tema importante"
titulo = "Lorem Ipsum"
cuerpo = ["Lorem Ipsum", "Dolor Sit Amet"]
despedida = "Un saludo"

firma = CFirma().crear_nombre("Enrique López").crear_telefono("666-666-666").maquetar()

email = CMail().anadir_destinatarios(destinatarios).anadir_asunto(asunto).anadir_titulo(titulo).anadir_cuerpo(cuerpo).anadir_despedida(despedida).anadir_firma(firma).maquetar()


print(f"""
Para: {email.destinatarios}
CC: {email.cc}
CCO: {email.cco}
Asunto: {email.asunto}

-- INICIO DEL MAIL --
{email.html()}
-- FINAL DEL MAIL --

Ficheros adjuntos: {email.adjuntos}
""")