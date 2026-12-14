"""Informes de email en HTML con el patrón Constructor (Builder).

Igual que el ejemplo del ordenador de clase:
    - InformeEmail (dataclass): el informe como tal.
    - CInformeEmail: el constructor. Pone valores por defecto, cada método
      crear_/agregar_ devuelve self para poder encadenar, y construir()
      valida y crea el informe.
"""

from dataclasses import dataclass


@dataclass
class InformeEmail:
    """El informe como tal."""

    asunto: str
    adjuntos: list[str]
    enviados: list[str]
    cc: list[str]
    cco: list[str]
    titulo: str
    introduccion: str | None
    parrafos: list[str]
    despedida: str
    firma: str
    telefono: str | None

    def a_html(self) -> str:
        """Devuelve el cuerpo del email en HTML."""
        html = f"<h1>{self.titulo}</h1>\n"
        if self.introduccion:
            html += f"<p>{self.introduccion}</p>\n"
        for parrafo in self.parrafos:
            html += f"<p>{parrafo}</p>\n"
        html += f"<p>{self.despedida}</p>\n"
        html += f"<p>{self.firma}</p>\n"
        if self.telefono:
            html += f"<p>Tel: {self.telefono}</p>\n"
        return html


class CInformeEmail:
    """Constructor del informe, pieza a pieza."""

    def __init__(self):
        # 1.º valores por defecto en TODOS los atributos
        self.asunto = None
        self.adjuntos = []
        self.enviados = []
        self.cc = []
        self.cco = []
        self.titulo = None
        self.introduccion = None
        self.parrafos = []
        self.despedida = "Un saludo"
        self.firma = None
        self.telefono = None

    def crear_asunto(self, asunto):
        self.asunto = asunto
        return self

    def agregar_adjunto(self, adjunto):
        self.adjuntos.append(adjunto)  # lista: se puede llamar varias veces
        return self

    def agregar_enviado(self, email):
        self.enviados.append(email)
        return self

    def agregar_cc(self, email):
        self.cc.append(email)
        return self

    def agregar_cco(self, email):
        self.cco.append(email)
        return self

    def crear_titulo(self, titulo):
        self.titulo = titulo
        return self

    def crear_introduccion(self, introduccion):
        self.introduccion = introduccion
        return self

    def agregar_parrafo(self, parrafo):
        self.parrafos.append(parrafo)
        return self

    def crear_despedida(self, despedida):
        self.despedida = despedida
        return self

    def crear_firma(self, firma, telefono=None):
        self.firma = firma
        self.telefono = telefono  # opcional
        return self

    def construir(self):
        # validación: sin esto no se puede enviar
        if not self.asunto or not self.enviados or not self.titulo or not self.firma:
            raise ValueError("Este informe no es correcto")

        return InformeEmail(
            self.asunto,
            self.adjuntos,
            self.enviados,
            self.cc,
            self.cco,
            self.titulo,
            self.introduccion if self.introduccion else None,
            self.parrafos,
            self.despedida,
            self.firma,
            self.telefono if self.telefono else None,
        )


if __name__ == "__main__":
    informe = (
        CInformeEmail()
        .crear_asunto("Informe mensual")
        .agregar_enviado("jefa@empresa.com")
        .agregar_cc("equipo@empresa.com")
        .agregar_adjunto("resumen.pdf")
        .crear_titulo("Resumen del mes")
        .crear_introduccion("Os paso el resumen.")
        .agregar_parrafo("Primer punto.")
        .agregar_parrafo("Segundo punto.")
        .crear_firma("Ana", telefono="600 000 000")
        .construir()
    )
    print(informe.__dict__)
    print(informe.a_html())

    try:
        CInformeEmail().crear_titulo("Sin asunto").construir()
    except ValueError as error:
        print(f"Ha habido un error {error.__class__.__name__}: {error}")
