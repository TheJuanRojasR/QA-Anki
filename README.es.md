<div align="center">

<h1>QA-Anki</h1>

<p><strong>256 conceptos de QA · 512 tarjetas por edición · Inglés y español</strong></p>

<p>
  <a href="https://thejuanrojasr.github.io/QA-Anki/"><img alt="Abrir vista previa" src="https://img.shields.io/badge/Abrir-Vista%20previa-6f42c1?style=for-the-badge"></a>
</p>

<p>
  <img alt="Anki 2.1+" src="https://img.shields.io/badge/Anki-2.1%2B-blue">
  <img alt="Código: MIT" src="https://img.shields.io/badge/c%C3%B3digo-MIT-green">
  <img alt="Contenido: CC BY-SA 4.0" src="https://img.shields.io/badge/contenido-CC%20BY--SA%204.0-lightgrey">
</p>

</div>

**QA-Anki** contiene dos mazos independientes de Anki para estudiar conceptos
de testing. Cada mazo tiene **256 conceptos** y **512 tarjetas**: una tarjeta
de comprensión conceptual y una de aplicación práctica.

La edición **inglesa** está completamente en inglés. La edición **española**
explica los conceptos en español, conserva los términos técnicos en inglés e
incluye **256 archivos de audio** para la pronunciación.

Read this in English: [README.md](README.md).

## Una nota del autor

> **¿Por qué hago esto?** Considero que el conocimiento es mejor cuando se
> puede compartir. Siento que no hay nada más satisfactorio en la vida que
> poder ayudar al prójimo.
>
> Si quieren apoyarme con alguna donación, pueden escribirme por privado.

## Contenido

- [Vista previa](#vista-previa)
- [Inicio rápido](#inicio-rápido)
- [Qué incluye](#qué-incluye)
- [Cómo son las tarjetas](#cómo-son-las-tarjetas)
- [Instalar](#instalar)
- [Consejos de estudio](#consejos-de-estudio)
- [Compilar desde el código](#compilar-desde-el-código)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Contenido y fuentes](#contenido-y-fuentes)
- [Licencia](#licencia)
- [Contribuir](#contribuir)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Aviso](#aviso)
- [Créditos](#créditos)

## Vista previa

| Inglés | Español |
|---|---|
| <a href="https://thejuanrojasr.github.io/QA-Anki/preview-en.html"><img src="docs/screenshots/preview-en.png" alt="Vista previa en inglés" width="100%"></a> | <a href="https://thejuanrojasr.github.io/QA-Anki/preview-es.html"><img src="docs/screenshots/preview-es.png" alt="Vista previa en español" width="100%"></a> |

Abrir las vistas previas interactivas:

- [Inicio de vistas previas](https://thejuanrojasr.github.io/QA-Anki/)
- [Vista previa en inglés](https://thejuanrojasr.github.io/QA-Anki/preview-en.html)
- [Vista previa en español](https://thejuanrojasr.github.io/QA-Anki/preview-es.html)

Son vistas previas HTML autocontenidas, no las plantillas de Anki.

**Descargar:**

[![Descargar EN](https://img.shields.io/badge/Descargar-EN-2ea44f?style=for-the-badge)](https://github.com/TheJuanRojasR/QA-Anki/releases/latest/download/qa_en.apkg)
[![Descargar ES](https://img.shields.io/badge/Descargar-ES-d97706?style=for-the-badge)](https://github.com/TheJuanRojasR/QA-Anki/releases/latest/download/qa_spa.apkg)

## Inicio rápido

1. Descargar la edición que se necesite con los botones de arriba o desde
   [Releases](https://github.com/TheJuanRojasR/QA-Anki/releases).
2. Importar el archivo `.apkg` en Anki.
3. Confirmar el total de **256 notas / 512 tarjetas**.
4. Empezar por los conceptos P1. Diez tarjetas nuevas por día (cinco conceptos)
   es un punto de partida práctico.

## Qué incluye

| | Inglés | Español |
|---|---|---|
| Mazo de Anki | `QA EN` | `QA Español` |
| Tipo de nota | `QA — English (Concept & Application)` | `QA — Concept & Application` |
| Paquete | `qa_en.apkg` | `qa_spa.apkg` |
| Conceptos | 256 | 256 |
| Tarjetas | 512 | 512 |
| Campos | 18 | 16 |
| Audio | — | 256 MP3 |
| Idioma | Inglés | Español con términos técnicos en inglés |

Cada edición conserva su propio tipo de nota, model ID, deck ID y GUIDs.
**No mezclar los dos tipos de nota.** Pueden convivir en la misma colección de
Anki sin conflictos.

## Cómo son las tarjetas

| Tarjeta A — Comprensión conceptual | Tarjeta B — Aplicación práctica |
|---|---|
| **Anverso:** término y pregunta | **Anverso:** escenario y pregunta |
| **Reverso:** concepto, ejemplo práctico, definición técnica e idea clave | **Reverso:** término, por qué el escenario es correcto, definición técnica e idea clave |

La edición española usa las etiquetas `A — Comprensión conceptual` y
`B — Aplicación práctica`, y agrega `Technical English` y `Simple English` en
los reversos. La edición inglesa usa etiquetas en inglés.

## Instalar

1. Descargar `qa_en.apkg` o `qa_spa.apkg` desde
   [Releases](https://github.com/TheJuanRojasR/QA-Anki/releases).
2. **Anki Desktop:** usar **Archivo → Importar** y elegir el archivo.
   **AnkiMobile / AnkiDroid:** abrir el archivo `.apkg` con Anki.
3. Confirmar el tipo de nota y el total de **256 notas / 512 tarjetas**.
4. El enterramiento de tarjetas hermanas es opcional. Desactivarlo si se
   quieren estudiar las tarjetas A y B del mismo concepto el mismo día;
   mantenerlo activo si se prefiere práctica espaciada.
5. El audio de la edición española ya está dentro del paquete. No hace falta
   descargar nada más.

## Consejos de estudio

- Empezar por los conceptos P1. El markdown fuente incluye la distribución
  completa de prioridades.
- Repasar primero la tarjeta A y dejar que Anki programe la B.
- Filtrar por prioridad con `tag:priority::P1`, `tag:priority::P2` o
  `tag:priority::P3`.
- Filtrar por módulo con `tag:module::test-design-and-coverage` u otro tag de
  módulo del mazo.
- Filtrar por edición con `tag:qa-en` o `tag:qa-spa`.
- En la edición española, el audio aparece en el anverso A y en ambos reversos.
  Nunca aparece en el anverso B, porque revelaría el término.
- Recordar la respuesta antes de revelarla. No memorizar cada frase del
  reverso.

## Compilar desde el código

Requiere Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python build.py qa_en            # -> decks/qa_en/qa_en.apkg
python build.py qa_spa           # -> decks/qa_spa/qa_spa.apkg
```

El build inglés usa el `decks/qa_en/notes.tsv` listo para Anki. El build
español usa el markdown fuente y detecta automáticamente
`decks/qa_spa/assets/qa-NNN.mp3` para completar el campo `Audio`.

Los `.apkg` generados **no se versionan en Git**. Se construyen y se adjuntan
al Release de GitHub.

## Estructura del repositorio

```text
decks/qa_en/       fuente inglesa: notes.tsv, plantillas, CSS, markdown
decks/qa_spa/      fuente española: markdown, plantillas, CSS, 256 audios
build/             módulos de build compartidos
docs/              vistas previas para navegador
release/           .apkg locales para el Release (ignorados por git)
build.py           CLI: python build.py qa_en | qa_spa
requirements.txt   genanki
LICENSE            MIT (código)
LICENSE-CONTENT    CC BY-SA 4.0 (contenido, audio y vistas previas)
THIRD_PARTY_NOTICES.md
CONTRIBUTING.md
CHANGELOG.md
```

## Contenido y fuentes

- 256 conceptos por edición: 196 originales más 60 ampliados en la edición
  española; la edición inglesa está adaptada de ella.
- Las definiciones son material de estudio parafraseado, no citas literales del
  glosario oficial de ISTQB.
- El markdown fuente cita ISTQB CTFL v4.0.1, el ISTQB Glossary y otras
  referencias como la Scrum Guide, MDN, OWASP, Git, Docker y la documentación
  de las herramientas de automatización. La lista completa está en los archivos
  fuente de cada edición.
- La edición inglesa no incluye audio por diseño; el campo `Audio` queda
  preparado para agregarlo más adelante.

## Licencia

| Alcance | Licencia | Archivo |
|---|---|---|
| Código (Python, plantillas de Anki, CSS) | MIT | [`LICENSE`](LICENSE) |
| Contenido (Markdown/TSV, audio, vistas previas, traducciones) | CC BY-SA 4.0 | [`LICENSE-CONTENT`](LICENSE-CONTENT) |

Las contribuciones se aceptan bajo las mismas licencias. Los créditos de
terceros están en [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Contribuir

Ver [`CONTRIBUTING.md`](CONTRIBUTING.md). En resumen:

- Reportar errores con la edición, `ConceptID`, tipo de tarjeta, texto actual,
  texto propuesto y fuente.
- Mantener los anversos B sin la respuesta.
- No copiar definiciones literales de ISTQB.
- Compilar y probar ambos tipos de tarjeta antes de abrir un pull request.

También existe una
[plantilla de issue para errata](.github/ISSUE_TEMPLATE/errata.md).

## Preguntas frecuentes

- **¿Hacen falta las dos ediciones?** No. Cada una es independiente; instalar
  solo la que se necesite.
- **¿La edición inglesa incluye audio?** No, por diseño. El campo `Audio` queda
  preparado por si se agrega más adelante.
- **¿La edición española incluye audio?** Sí. Los 256 MP3 están dentro de
  `qa_spa.apkg`.
- **¿Se pueden editar las tarjetas o agregar conceptos?** Sí. Hacer un fork,
  editar la fuente, reconstruir y abrir un pull request.
- **¿Funciona en el móvil?** Sí. Abrir el `.apkg` con AnkiMobile o AnkiDroid.
- **¿Es material oficial de ISTQB?** No. Es material de estudio no oficial;
  verificar la terminología contra el syllabus y el glosario oficiales.
- **¿Por qué hay dos tipos de nota?** Las ediciones tienen idiomas y esquemas
  de campos distintos. Mantenerlos separados evita conflictos y filtración de
  respuestas.

## Aviso

> Este es material de estudio no oficial. No está afiliado, respaldado ni
> patrocinado por ISTQB. ISTQB® es una marca registrada de International
> Software Testing Qualifications Board. Verificar siempre la terminología
> contra el syllabus y el glosario oficiales.

## Créditos

- Audio generado con [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
  (Apache 2.0), voz `af_heart`.
- Paquetes de Anki generados con
  [genanki](https://github.com/kerrickstaley/genanki) (MIT).
- Fuentes de referencia listadas en el markdown de los mazos y en
  [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
