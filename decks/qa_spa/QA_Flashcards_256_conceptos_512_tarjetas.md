# QA FLASHCARDS — Comprensión y aplicación práctica

**Idioma principal:** español · **Terminología:** inglés · **Nivel de inglés de apoyo:** Simple English (aproximadamente A2–B1, según la complejidad técnica).

**256 conceptos · 512 tarjetas · 196 originales + 60 añadidos**  
Edición de estudio — 26 de noviembre de 2026.

## 1. Cómo usar este documento

Este archivo contiene el contenido completo, no un mazo importable de Anki ni una interfaz ejecutable. Cada concepto tiene dos tarjetas independientes, A y B, con anverso y reverso completos. Los IDs son estables: QA-001-A, QA-001-B, etc. Se conserva el orden y la numeración original de los 196 conceptos; las ampliaciones empiezan en QA-197.

- **A — Comprensión:** mira el término en inglés y explica su significado en español con tus palabras. El reverso incluye traducción, concepto, ejemplo, referencia técnica en inglés y Simple English.
- **B — Aplicación:** lee una situación y recupera el término técnico en inglés. El reverso comparte la definición y explica por qué el escenario representa ese concepto. Algunos sinónimos y herramientas requieren pistas de vocabulario, contexto o características; no fuerzan diferencias inexistentes.
- **Referencia técnica en inglés:** definiciones de estudio redactadas en inglés técnico, no citas textuales oficiales. Las fuentes de consulta aparecen por módulo y al final. No todos los conceptos existen en ISTQB ni forman parte del temario CTFL. No se ha cotejado cada entrada individual del glosario ni la documentación de cada herramienta línea por línea.
- **Audio:** no se incluye transcripción fonética ni audio. Si se implementa una tarjeta de Anki, se recomienda un botón de audio junto al título inglés en el anverso A y en ambos reversos; nunca en el anverso B porque revelaría el término. El contenido de la tarjeta no depende del audio.

### Orden sugerido de estudio

| Prioridad | Significado | Conceptos | Tarjetas |
|---|---|---:|---:|
| P1 | Fundamentos, diseño y gestión de pruebas: comenzar aquí | 116 | 232 |
| P2 | QA práctico, web, API, procesos y herramientas generales | 107 | 214 |
| P3 | Profundización, herramientas concretas y áreas especializadas | 33 | 66 |

Empieza por **10 tarjetas nuevas al día (5 conceptos)** y realiza los repasos programados antes de sumar tarjetas. Prioriza comprender primero la tarjeta A y deja que Anki programe la B en otro momento, cuando sea posible. Aumenta el ritmo solo si los repasos siguen siendo manejables. La prioridad es una recomendación pedagógica para QA junior, no el peso oficial del examen ni una obligación de estudiar las 512 de inmediato.

### Identidad visual y campos de implementación

| Elemento | Valor |
|---|---|
| Fondo | `#19191F` |
| Superficie | `#27252D` |
| Concepto / pregunta | `#B19AEE` |
| Ejemplo / escenario / justificación | `#E7BE80` |
| Simple English | `#92CDB0` |
| Encabezado | Módulo + categoría; icono de capas y marcador como decoración |
| Anverso A | Término técnico → pregunta → «Explícalo con tus propias palabras» |
| Anverso B | Pregunta → escenario destacado → «Identifica el concepto en inglés» |
| Reversos | Término → traducción → concepto → ejemplo o justificación → Technical English → Simple English |

Usar **Technical English** en lugar de «ISTQB Definition» para no presentar una paráfrasis propia o una definición de otra disciplina como texto oficial. Mantener la referencia visible (no desplegable), como en el diseño acordado. Los ejemplos son deliberadamente cortos y no requieren gráficos; si más adelante se añaden iconos, deben ayudar a comprender sin revelar la respuesta.

### Notas de precisión terminológica

- **Defect / bug / fault:** sinónimos en muchos contextos; defect es el término formal habitual. Error es la equivocación humana y failure es el fallo observable.
- **Unit testing / component testing:** normalmente nombres del mismo nivel; **integration testing** se desglosa en integración de componentes e integración de sistemas.
- **Retesting / confirmation testing:** normalmente sinónimos. Regression testing busca efectos no deseados de cambios, incluso fuera del área corregida.
- **Smoke / sanity:** convenciones habituales, con diferencias según la organización; no asumir una clasificación universal.
- **Black-box / white-box:** métodos de diseño y enfoques de prueba; no niveles de prueba. En CTFL v4.0.1 también se presentan como tipos de prueba.
- **Use Case Testing, Pairwise, Grey-box** y otros términos se conservan por su valor profesional; no todos son técnicas examinadas explícitamente en CTFL v4.0.1.
- **Definition of Ready, story points, epic, user story y bug bash** no son requisitos formales de Scrum. Daily Standup suele usarse para Daily Scrum, pero no son necesariamente idénticos en todos los equipos.
- **Mock, stub, spy, fake:** los nombres varían según librerías; aquí se distinguen por su propósito predominante.
- **Deployment / release:** instalar software no necesariamente equivale a habilitarlo para usuarios. **CI/CD** puede referirse a entrega continua o despliegue continuo.

## 2. Índice de módulos

| Módulo | Conceptos | IDs de concepto |
|---|---:|---|
| Fundamentos y calidad | 14 | 001–014 |
| Artefactos y casos de prueba | 19 | 015–033 |
| Niveles, alcance y objetivos de prueba | 12 | 034–045 |
| Tipos de prueba y enfoques | 20 | 046–065 |
| Diseño de pruebas y cobertura | 22 | 066–087 |
| Agile y procesos | 28 | 088–115 |
| Automatización | 25 | 116–140 |
| Desarrollo guiado y dobles de prueba | 7 | 141–147 |
| APIs y arquitectura de pruebas | 17 | 148–164 |
| Git, entornos y operaciones | 30 | 165–194 |
| Objetivos y ejecución | 2 | 195–196 |
| Ampliación A — Fundamentos ISTQB y principios | 12 | 197–208 |
| Ampliación B — Actividades, gestión y revisión | 23 | 209–231 |
| Ampliación C — API, web y automatización | 17 | 232–248 |
| Ampliación D — Trabajo práctico de QA | 8 | 249–256 |

---

## 3. Tarjetas completas


## Fundamentos y calidad

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 001. Flaky Test

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** QA Fundamentals

#### QA-001-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Flaky Test  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Flaky Test  
**Traducción:** Prueba inestable

**CONCEPTO**  
Prueba que alterna entre éxito y fallo sin un cambio relevante en lo probado.

**EJEMPLO PRÁCTICO**  
Un test de interfaz falla ocasionalmente por una espera insuficiente.

**TECHNICAL ENGLISH**  
A test with inconsistent outcomes under equivalent conditions.

**SIMPLE ENGLISH**  
A test that sometimes passes and sometimes fails under the same conditions.

#### QA-001-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Cómo se clasifica?

**ESCENARIO PRÁCTICO**  
En la misma versión y con los mismos datos, una prueba automatizada pasa tres veces y falla dos por sincronización.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Flaky Test  
**Traducción:** Prueba inestable

**CONCEPTO**  
Prueba que alterna entre éxito y fallo sin un cambio relevante en lo probado.

**¿POR QUÉ ES CORRECTO?**  
El resultado cambia sin cambios funcionales; la prueba no es fiable.

**TECHNICAL ENGLISH**  
A test with inconsistent outcomes under equivalent conditions.

**SIMPLE ENGLISH**  
A test that sometimes passes and sometimes fails under the same conditions.

---

### 002. Edge Case

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** QA Fundamentals

#### QA-002-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Edge Case  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Edge Case  
**Traducción:** Caso extremo

**CONCEPTO**  
Situación poco habitual situada en el límite o extremo de las condiciones de uso.

**EJEMPLO PRÁCTICO**  
Subir un archivo del máximo tamaño permitido.

**TECHNICAL ENGLISH**  
A scenario involving extreme or unusual operating conditions.

**SIMPLE ENGLISH**  
An unusual situation at the limits of normal use.

#### QA-002-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Cómo se denomina esa situación, no la técnica?

**ESCENARIO PRÁCTICO**  
Una aplicación acepta nombres de hasta 100 caracteres; QA prueba un nombre de exactamente 100 caracteres como situación extrema.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Edge Case  
**Traducción:** Caso extremo

**CONCEPTO**  
Situación poco habitual situada en el límite o extremo de las condiciones de uso.

**¿POR QUÉ ES CORRECTO?**  
Se trata de una condición extrema de uso.

**TECHNICAL ENGLISH**  
A scenario involving extreme or unusual operating conditions.

**SIMPLE ENGLISH**  
An unusual situation at the limits of normal use.

---

### 003. QA

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-003-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** QA  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** QA  
**Traducción:** Aseguramiento de la calidad
**Nombre completo:** Quality Assurance

**CONCEPTO**  
Actividades orientadas a mejorar procesos y prevenir problemas de calidad.

**EJEMPLO PRÁCTICO**  
Definir una política de revisión de requisitos.

**TECHNICAL ENGLISH**  
Process-oriented activities that provide confidence in meeting quality requirements.

**SIMPLE ENGLISH**  
Improving processes to prevent quality problems.

#### QA-003-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué disciplina aplica?

**ESCENARIO PRÁCTICO**  
La empresa introduce revisiones y estándares de desarrollo para evitar que los defectos aparezcan.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** QA  
**Traducción:** Aseguramiento de la calidad
**Nombre completo:** Quality Assurance

**CONCEPTO**  
Actividades orientadas a mejorar procesos y prevenir problemas de calidad.

**¿POR QUÉ ES CORRECTO?**  
El enfoque está en prevenir problemas mediante procesos, no solo inspeccionar resultados.

**TECHNICAL ENGLISH**  
Process-oriented activities that provide confidence in meeting quality requirements.

**SIMPLE ENGLISH**  
Improving processes to prevent quality problems.

---

### 004. QC

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-004-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** QC  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** QC  
**Traducción:** Control de calidad
**Nombre completo:** Quality Control

**CONCEPTO**  
Actividades que evalúan productos o resultados para comprobar si cumplen requisitos de calidad.

**EJEMPLO PRÁCTICO**  
Inspeccionar una entrega antes de aprobarla.

**TECHNICAL ENGLISH**  
Product-oriented activities used to evaluate conformity to quality requirements.

**SIMPLE ENGLISH**  
Checking a product to find quality problems.

#### QA-004-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué disciplina realiza?

**ESCENARIO PRÁCTICO**  
Un equipo inspecciona una versión ya construida y registra incumplimientos de sus requisitos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** QC  
**Traducción:** Control de calidad
**Nombre completo:** Quality Control

**CONCEPTO**  
Actividades que evalúan productos o resultados para comprobar si cumplen requisitos de calidad.

**¿POR QUÉ ES CORRECTO?**  
Se evalúa el producto obtenido, en lugar de mejorar el proceso preventivamente.

**TECHNICAL ENGLISH**  
Product-oriented activities used to evaluate conformity to quality requirements.

**SIMPLE ENGLISH**  
Checking a product to find quality problems.

---

### 005. Software Quality

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-005-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Software Quality  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Software Quality  
**Traducción:** Calidad del software

**CONCEPTO**  
Grado en que el software satisface requisitos y necesidades relevantes de sus usuarios.

**EJEMPLO PRÁCTICO**  
Una aplicación es útil, estable y fácil de usar.

**TECHNICAL ENGLISH**  
The degree to which software meets specified and stakeholder quality needs.

**SIMPLE ENGLISH**  
How well software meets requirements and user needs.

#### QA-005-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué propiedad global estudia?

**ESCENARIO PRÁCTICO**  
El equipo evalúa conjuntamente seguridad, fiabilidad, facilidad de uso y comportamiento funcional.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Software Quality  
**Traducción:** Calidad del software

**CONCEPTO**  
Grado en que el software satisface requisitos y necesidades relevantes de sus usuarios.

**¿POR QUÉ ES CORRECTO?**  
Se consideran varias características del producto frente a las necesidades.

**TECHNICAL ENGLISH**  
The degree to which software meets specified and stakeholder quality needs.

**SIMPLE ENGLISH**  
How well software meets requirements and user needs.

---

### 006. Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-006-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Testing  
**Traducción:** Pruebas de software

**CONCEPTO**  
Actividades para evaluar un objeto de prueba, detectar problemas y aportar información sobre su calidad.

**EJEMPLO PRÁCTICO**  
Revisar un requisito y ejecutar una prueba de compra.

**TECHNICAL ENGLISH**  
Activities that evaluate test objects and provide information about quality and defects.

**SIMPLE ENGLISH**  
Checking software or related work to learn about its quality.

#### QA-006-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué actividad general realiza?

**ESCENARIO PRÁCTICO**  
QA revisa una especificación, diseña casos y ejecuta el sistema para descubrir problemas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Testing  
**Traducción:** Pruebas de software

**CONCEPTO**  
Actividades para evaluar un objeto de prueba, detectar problemas y aportar información sobre su calidad.

**¿POR QUÉ ES CORRECTO?**  
Incluye tanto evaluación estática como ejecución del software.

**TECHNICAL ENGLISH**  
Activities that evaluate test objects and provide information about quality and defects.

**SIMPLE ENGLISH**  
Checking software or related work to learn about its quality.

---

### 007. Defect

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-007-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Defect  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Defect  
**Traducción:** Defecto

**CONCEPTO**  
Imperfección en un producto de trabajo que puede impedir que cumpla sus requisitos.

**EJEMPLO PRÁCTICO**  
Una fórmula incorrecta en el código de descuentos.

**TECHNICAL ENGLISH**  
An imperfection in a work product that may cause incorrect behavior.

**SIMPLE ENGLISH**  
A problem in a requirement, design, or code.

#### QA-007-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿qué se encontró?

**ESCENARIO PRÁCTICO**  
Una revisión encuentra una condición incorrecta antes de ejecutar el programa. En terminología formal de testing,

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Defect  
**Traducción:** Defecto

**CONCEPTO**  
Imperfección en un producto de trabajo que puede impedir que cumpla sus requisitos.

**¿POR QUÉ ES CORRECTO?**  
La imperfección existe en el producto de trabajo, aunque no se haya observado un fallo.

**TECHNICAL ENGLISH**  
An imperfection in a work product that may cause incorrect behavior.

**SIMPLE ENGLISH**  
A problem in a requirement, design, or code.

---

### 008. Bug

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-008-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Bug  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Bug  
**Traducción:** Error o defecto (uso coloquial)

**CONCEPTO**  
Nombre informal de un defecto de software; suele utilizarse como sinónimo de defect.

**EJEMPLO PRÁCTICO**  
Un botón tiene un controlador incorrecto.

**TECHNICAL ENGLISH**  
An informal term commonly used for a software defect.

**SIMPLE ENGLISH**  
A problem in the software that needs attention.

#### QA-008-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué término coloquial en inglés suele usar?

**ESCENARIO PRÁCTICO**  
En una conversación informal, el desarrollador llama al defecto «un problema del código que hay que arreglar».

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Bug  
**Traducción:** Error o defecto (uso coloquial)

**CONCEPTO**  
Nombre informal de un defecto de software; suele utilizarse como sinónimo de defect.

**¿POR QUÉ ES CORRECTO?**  
Es el sinónimo informal de defect; no constituye una categoría distinta.

**TECHNICAL ENGLISH**  
An informal term commonly used for a software defect.

**SIMPLE ENGLISH**  
A problem in the software that needs attention.

---

### 009. Error

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-009-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Error  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Error  
**Traducción:** Equivocación humana

**CONCEPTO**  
Acción o decisión humana incorrecta que puede introducir un defecto.

**EJEMPLO PRÁCTICO**  
Un analista interpreta mal la regla de impuestos.

**TECHNICAL ENGLISH**  
A human action that produces an incorrect outcome or work product.

**SIMPLE ENGLISH**  
A mistake made by a person.

#### QA-009-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Cómo se llama su equivocación humana, no el código resultante?

**ESCENARIO PRÁCTICO**  
Un programador lee mal una especificación y escribe una condición incorrecta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Error  
**Traducción:** Equivocación humana

**CONCEPTO**  
Acción o decisión humana incorrecta que puede introducir un defecto.

**¿POR QUÉ ES CORRECTO?**  
La acción humana puede originar el defecto.

**TECHNICAL ENGLISH**  
A human action that produces an incorrect outcome or work product.

**SIMPLE ENGLISH**  
A mistake made by a person.

---

### 010. Fault

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-010-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Fault  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Fault  
**Traducción:** Falla interna o defecto

**CONCEPTO**  
Sinónimo técnico de defect: condición incorrecta en un producto de trabajo.

**EJEMPLO PRÁCTICO**  
Una condición lógica errónea en un módulo.

**TECHNICAL ENGLISH**  
A technical synonym for a defect within a work product.

**SIMPLE ENGLISH**  
A problem inside a system or its code.

#### QA-010-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Cuál es?

**ESCENARIO PRÁCTICO**  
Un manual de fiabilidad usa un término inglés de cinco letras para la condición interna que puede provocar un fallo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Fault  
**Traducción:** Falla interna o defecto

**CONCEPTO**  
Sinónimo técnico de defect: condición incorrecta en un producto de trabajo.

**¿POR QUÉ ES CORRECTO?**  
Fault es sinónimo de defect; la pista terminológica evita una distinción artificial.

**TECHNICAL ENGLISH**  
A technical synonym for a defect within a work product.

**SIMPLE ENGLISH**  
A problem inside a system or its code.

---

### 011. Failure

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-011-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Failure  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Failure  
**Traducción:** Fallo observable

**CONCEPTO**  
Evento en que un sistema no realiza una función como se requiere durante su operación.

**EJEMPLO PRÁCTICO**  
La aplicación cobra dos veces al cliente.

**TECHNICAL ENGLISH**  
An event in which observed behavior deviates from required behavior.

**SIMPLE ENGLISH**  
When software does not work as required.

#### QA-011-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué evento observable ocurrió?

**ESCENARIO PRÁCTICO**  
Al confirmar un pago, el sistema muestra una pantalla en blanco en lugar del recibo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Failure  
**Traducción:** Fallo observable

**CONCEPTO**  
Evento en que un sistema no realiza una función como se requiere durante su operación.

**¿POR QUÉ ES CORRECTO?**  
El comportamiento en ejecución se apartó de lo requerido.

**TECHNICAL ENGLISH**  
An event in which observed behavior deviates from required behavior.

**SIMPLE ENGLISH**  
When software does not work as required.

---

### 012. Root Cause

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-012-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Root Cause  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Root Cause  
**Traducción:** Causa raíz

**CONCEPTO**  
Causa subyacente de un problema cuya eliminación ayuda a evitar su repetición.

**EJEMPLO PRÁCTICO**  
Una regla de negocio desactualizada origina varios defectos.

**TECHNICAL ENGLISH**  
An underlying cause whose correction can prevent recurrence of a problem.

**SIMPLE ENGLISH**  
The main underlying reason why a problem happens.

#### QA-012-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué se identificó?

**ESCENARIO PRÁCTICO**  
Tras investigar cobros duplicados, se descubre que el diseño nunca contempló reintentos seguros.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Root Cause  
**Traducción:** Causa raíz

**CONCEPTO**  
Causa subyacente de un problema cuya eliminación ayuda a evitar su repetición.

**¿POR QUÉ ES CORRECTO?**  
Se encontró el origen subyacente, no solo el síntoma.

**TECHNICAL ENGLISH**  
An underlying cause whose correction can prevent recurrence of a problem.

**SIMPLE ENGLISH**  
The main underlying reason why a problem happens.

---

### 013. Verification

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-013-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Verification  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Verification  
**Traducción:** Verificación

**CONCEPTO**  
Comprobación de que un producto de trabajo satisface requisitos especificados.

**EJEMPLO PRÁCTICO**  
Comparar una fórmula implementada con la especificación.

**TECHNICAL ENGLISH**  
Evaluation of whether a work product fulfills specified requirements.

**SIMPLE ENGLISH**  
Checking whether we built what the specification asks for.

#### QA-013-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
QA comprueba que el formulario contiene los cinco campos exigidos en el documento.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Verification  
**Traducción:** Verificación

**CONCEPTO**  
Comprobación de que un producto de trabajo satisface requisitos especificados.

**¿POR QUÉ ES CORRECTO?**  
La referencia son requisitos especificados, no la utilidad real para el usuario.

**TECHNICAL ENGLISH**  
Evaluation of whether a work product fulfills specified requirements.

**SIMPLE ENGLISH**  
Checking whether we built what the specification asks for.

---

### 014. Validation

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-014-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Título:** Validation  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Validation  
**Traducción:** Validación

**CONCEPTO**  
Comprobación de que el producto satisface las necesidades del usuario y su uso previsto.

**EJEMPLO PRÁCTICO**  
Usuarios prueban si un sistema agiliza su trabajo.

**TECHNICAL ENGLISH**  
Evaluation of whether a product meets intended use and stakeholder needs.

**SIMPLE ENGLISH**  
Checking whether we built the right product for users.

#### QA-014-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT  
**Pregunta:** ¿Qué realizan?

**ESCENARIO PRÁCTICO**  
Aunque el sistema cumple el documento, los cajeros prueban si realmente permite atender clientes de forma adecuada.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Validation  
**Traducción:** Validación

**CONCEPTO**  
Comprobación de que el producto satisface las necesidades del usuario y su uso previsto.

**¿POR QUÉ ES CORRECTO?**  
Se evalúa la adecuación al uso y las necesidades reales.

**TECHNICAL ENGLISH**  
Evaluation of whether a product meets intended use and stakeholder needs.

**SIMPLE ENGLISH**  
Checking whether we built the right product for users.

---


## Artefactos y casos de prueba

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 015. Test Case

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-015-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Case  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Case  
**Traducción:** Caso de prueba

**CONCEPTO**  
Conjunto especificado de condiciones, entradas, acciones y resultados esperados para evaluar algo.

**EJEMPLO PRÁCTICO**  
TC-01: credenciales válidas permiten ingresar.

**TECHNICAL ENGLISH**  
A defined set of conditions, inputs, actions, and expected outcomes for a test.

**SIMPLE ENGLISH**  
Instructions and expected results for checking something.

#### QA-015-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué artefacto crea?

**ESCENARIO PRÁCTICO**  
QA documenta datos de entrada, precondiciones, pasos y resultado esperado para verificar un descuento.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Case  
**Traducción:** Caso de prueba

**CONCEPTO**  
Conjunto especificado de condiciones, entradas, acciones y resultados esperados para evaluar algo.

**¿POR QUÉ ES CORRECTO?**  
Contiene la información concreta necesaria para realizar y evaluar una prueba.

**TECHNICAL ENGLISH**  
A defined set of conditions, inputs, actions, and expected outcomes for a test.

**SIMPLE ENGLISH**  
Instructions and expected results for checking something.

---

### 016. Test Scenario

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-016-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Scenario  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Scenario  
**Traducción:** Escenario de prueba

**CONCEPTO**  
Situación o flujo de alto nivel que orienta qué comprobar, normalmente sin pasos detallados.

**EJEMPLO PRÁCTICO**  
Verificar la recuperación de contraseña.

**TECHNICAL ENGLISH**  
A high-level description of a situation or flow to be tested.

**SIMPLE ENGLISH**  
A situation that needs to be tested.

#### QA-016-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué tipo de descripción es?

**ESCENARIO PRÁCTICO**  
En una lista de pruebas figura «cliente devuelve un pedido», sin datos ni pasos concretos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Scenario  
**Traducción:** Escenario de prueba

**CONCEPTO**  
Situación o flujo de alto nivel que orienta qué comprobar, normalmente sin pasos detallados.

**¿POR QUÉ ES CORRECTO?**  
Describe una situación general, no un caso detallado.

**TECHNICAL ENGLISH**  
A high-level description of a situation or flow to be tested.

**SIMPLE ENGLISH**  
A situation that needs to be tested.

---

### 017. Test Plan

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-017-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Plan  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Plan  
**Traducción:** Plan de pruebas

**CONCEPTO**  
Documento que organiza objetivos, alcance, enfoque, recursos y calendario de una actividad de prueba.

**EJEMPLO PRÁCTICO**  
Planificar la prueba de una nueva versión en dos semanas.

**TECHNICAL ENGLISH**  
A plan describing testing scope, objectives, approach, resources, and schedule.

**SIMPLE ENGLISH**  
A document that explains how testing will be organized.

#### QA-017-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué crea?

**ESCENARIO PRÁCTICO**  
QA prepara un documento para esta entrega con responsables, fechas, riesgos y criterios de salida.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Plan  
**Traducción:** Plan de pruebas

**CONCEPTO**  
Documento que organiza objetivos, alcance, enfoque, recursos y calendario de una actividad de prueba.

**¿POR QUÉ ES CORRECTO?**  
Organiza el trabajo de prueba de un proyecto o entrega específica.

**TECHNICAL ENGLISH**  
A plan describing testing scope, objectives, approach, resources, and schedule.

**SIMPLE ENGLISH**  
A document that explains how testing will be organized.

---

### 018. Test Suite

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-018-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Suite  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Suite  
**Traducción:** Conjunto de pruebas

**CONCEPTO**  
Colección de casos o procedimientos de prueba agrupados para un propósito.

**EJEMPLO PRÁCTICO**  
Agrupar los casos de inicio de sesión.

**TECHNICAL ENGLISH**  
A collection of test cases or procedures grouped for a testing purpose.

**SIMPLE ENGLISH**  
A group of tests that belong together.

#### QA-018-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué artefacto es?

**ESCENARIO PRÁCTICO**  
Se reúnen 25 casos de facturación en una carpeta ejecutable como conjunto.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Suite  
**Traducción:** Conjunto de pruebas

**CONCEPTO**  
Colección de casos o procedimientos de prueba agrupados para un propósito.

**¿POR QUÉ ES CORRECTO?**  
Es una agrupación de casos relacionados.

**TECHNICAL ENGLISH**  
A collection of test cases or procedures grouped for a testing purpose.

**SIMPLE ENGLISH**  
A group of tests that belong together.

---

### 019. Test Strategy

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-019-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Strategy  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Strategy  
**Traducción:** Estrategia de pruebas

**CONCEPTO**  
Orientación general que define cómo abordar las pruebas según objetivos, riesgos y contexto.

**EJEMPLO PRÁCTICO**  
Priorizar API y riesgos financieros en los proyectos.

**TECHNICAL ENGLISH**  
A high-level direction for selecting and organizing testing approaches.

**SIMPLE ENGLISH**  
The general approach a team uses for testing.

#### QA-019-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué define?

**ESCENARIO PRÁCTICO**  
La organización decide que todos los productos tendrán pruebas tempranas, automatización por capas y priorización por riesgo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Strategy  
**Traducción:** Estrategia de pruebas

**CONCEPTO**  
Orientación general que define cómo abordar las pruebas según objetivos, riesgos y contexto.

**¿POR QUÉ ES CORRECTO?**  
Establece una orientación general, no el calendario de una entrega.

**TECHNICAL ENGLISH**  
A high-level direction for selecting and organizing testing approaches.

**SIMPLE ENGLISH**  
The general approach a team uses for testing.

---

### 020. Severity

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-020-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Severity  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Severity  
**Traducción:** Severidad

**CONCEPTO**  
Grado de impacto de un defecto sobre el sistema, los usuarios o las operaciones.

**EJEMPLO PRÁCTICO**  
Una pérdida de datos tiene impacto crítico.

**TECHNICAL ENGLISH**  
The degree of impact caused by a defect.

**SIMPLE ENGLISH**  
How serious a defect is.

#### QA-020-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué atributo asigna?

**ESCENARIO PRÁCTICO**  
Un fallo impide guardar historias clínicas; QA califica su impacto independientemente de la fecha de arreglo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Severity  
**Traducción:** Severidad

**CONCEPTO**  
Grado de impacto de un defecto sobre el sistema, los usuarios o las operaciones.

**¿POR QUÉ ES CORRECTO?**  
Se mide el daño causado, no la urgencia de resolución.

**TECHNICAL ENGLISH**  
The degree of impact caused by a defect.

**SIMPLE ENGLISH**  
How serious a defect is.

---

### 021. Priority

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-021-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Priority  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Priority  
**Traducción:** Prioridad

**CONCEPTO**  
Importancia o urgencia asignada para atender un elemento frente a otros.

**EJEMPLO PRÁCTICO**  
Corregir primero un error visible en una campaña activa.

**TECHNICAL ENGLISH**  
The relative urgency or order in which an item should be addressed.

**SIMPLE ENGLISH**  
How soon something should be handled.

#### QA-021-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué atributo es alto?

**ESCENARIO PRÁCTICO**  
Un error tipográfico de bajo impacto debe arreglarse antes del lanzamiento de hoy.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Priority  
**Traducción:** Prioridad

**CONCEPTO**  
Importancia o urgencia asignada para atender un elemento frente a otros.

**¿POR QUÉ ES CORRECTO?**  
La urgencia puede ser alta aunque la severidad sea baja.

**TECHNICAL ENGLISH**  
The relative urgency or order in which an item should be addressed.

**SIMPLE ENGLISH**  
How soon something should be handled.

---

### 022. Expected Result

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-022-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Expected Result  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Expected Result  
**Traducción:** Resultado esperado

**CONCEPTO**  
Comportamiento que debería obtenerse según una referencia válida.

**EJEMPLO PRÁCTICO**  
Un usuario inválido recibe un mensaje de acceso denegado.

**TECHNICAL ENGLISH**  
The outcome predicted from a valid test basis or oracle.

**SIMPLE ENGLISH**  
What should happen during a test.

#### QA-022-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué campo completa?

**ESCENARIO PRÁCTICO**  
Antes de ejecutar el caso, QA anota que el pedido debe aparecer como pagado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Expected Result  
**Traducción:** Resultado esperado

**CONCEPTO**  
Comportamiento que debería obtenerse según una referencia válida.

**¿POR QUÉ ES CORRECTO?**  
Es la expectativa previa con la que se comparará lo observado.

**TECHNICAL ENGLISH**  
The outcome predicted from a valid test basis or oracle.

**SIMPLE ENGLISH**  
What should happen during a test.

---

### 023. Actual Result

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-023-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Actual Result  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Actual Result  
**Traducción:** Resultado real

**CONCEPTO**  
Comportamiento que se observa al ejecutar una prueba.

**EJEMPLO PRÁCTICO**  
La aplicación devuelve un mensaje distinto al previsto.

**TECHNICAL ENGLISH**  
The outcome actually observed during test execution.

**SIMPLE ENGLISH**  
What really happens during a test.

#### QA-023-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué campo de resultados está documentando?

**ESCENARIO PRÁCTICO**  
Al ejecutar una devolución, QA registra que aparece HTTP 500.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Actual Result  
**Traducción:** Resultado real

**CONCEPTO**  
Comportamiento que se observa al ejecutar una prueba.

**¿POR QUÉ ES CORRECTO?**  
Registra lo observado, aunque sea incorrecto.

**TECHNICAL ENGLISH**  
The outcome actually observed during test execution.

**SIMPLE ENGLISH**  
What really happens during a test.

---

### 024. Steps To Reproduce

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-024-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Steps To Reproduce  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Steps To Reproduce  
**Traducción:** Pasos para reproducir

**CONCEPTO**  
Secuencia de acciones y condiciones necesarias para volver a observar un problema.

**EJEMPLO PRÁCTICO**  
Abrir el carrito, aplicar cupón y pagar.

**TECHNICAL ENGLISH**  
Actions and conditions needed to reproduce an observed issue.

**SIMPLE ENGLISH**  
Instructions to make a problem happen again.

#### QA-024-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué sección del reporte necesita?

**ESCENARIO PRÁCTICO**  
Un desarrollador pide la secuencia exacta que provoca un cierre inesperado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Steps To Reproduce  
**Traducción:** Pasos para reproducir

**CONCEPTO**  
Secuencia de acciones y condiciones necesarias para volver a observar un problema.

**¿POR QUÉ ES CORRECTO?**  
Permite repetir el comportamiento observado.

**TECHNICAL ENGLISH**  
Actions and conditions needed to reproduce an observed issue.

**SIMPLE ENGLISH**  
Instructions to make a problem happen again.

---

### 025. Bug Report

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-025-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Bug Report  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Bug Report  
**Traducción:** Reporte de defecto

**CONCEPTO**  
Registro que comunica un problema, su contexto, evidencias e impacto para investigarlo y gestionarlo.

**EJEMPLO PRÁCTICO**  
Registrar versión, pasos, resultado y evidencia de un fallo.

**TECHNICAL ENGLISH**  
A record communicating an observed issue and information needed to investigate it.

**SIMPLE ENGLISH**  
A document that describes a software problem.

#### QA-025-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué artefacto produce?

**ESCENARIO PRÁCTICO**  
QA crea un ticket con título, entorno, pasos, comportamiento esperado y capturas del problema.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Bug Report  
**Traducción:** Reporte de defecto

**CONCEPTO**  
Registro que comunica un problema, su contexto, evidencias e impacto para investigarlo y gestionarlo.

**¿POR QUÉ ES CORRECTO?**  
Reúne información para investigar y dar seguimiento al defecto.

**TECHNICAL ENGLISH**  
A record communicating an observed issue and information needed to investigate it.

**SIMPLE ENGLISH**  
A document that describes a software problem.

---

### 026. Requirement

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-026-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Requirement  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Requirement  
**Traducción:** Requisito

**CONCEPTO**  
Necesidad, capacidad o condición que un producto debe satisfacer.

**EJEMPLO PRÁCTICO**  
El sistema debe permitir exportar facturas.

**TECHNICAL ENGLISH**  
A stated need, capability, or constraint that a product must satisfy.

**SIMPLE ENGLISH**  
Something the product must do or meet.

#### QA-026-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué tipo de información es?

**ESCENARIO PRÁCTICO**  
El negocio establece que toda transferencia debe requerir aprobación para montos superiores a un millón.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Requirement  
**Traducción:** Requisito

**CONCEPTO**  
Necesidad, capacidad o condición que un producto debe satisfacer.

**¿POR QUÉ ES CORRECTO?**  
Expresa una condición que el sistema debe cumplir.

**TECHNICAL ENGLISH**  
A stated need, capability, or constraint that a product must satisfy.

**SIMPLE ENGLISH**  
Something the product must do or meet.

---

### 027. Acceptance Criteria

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-027-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Acceptance Criteria  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Acceptance Criteria  
**Traducción:** Criterios de aceptación

**CONCEPTO**  
Condiciones que deben satisfacerse para aceptar un elemento o funcionalidad.

**EJEMPLO PRÁCTICO**  
La recuperación debe enviar un enlace de un solo uso.

**TECHNICAL ENGLISH**  
Conditions used to determine whether a work item is acceptable.

**SIMPLE ENGLISH**  
Conditions that must be met to accept a feature.

#### QA-027-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Cómo se llaman?

**ESCENARIO PRÁCTICO**  
Una historia de registro incluye condiciones verificables para correo duplicado, contraseña válida y confirmación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Acceptance Criteria  
**Traducción:** Criterios de aceptación

**CONCEPTO**  
Condiciones que deben satisfacerse para aceptar un elemento o funcionalidad.

**¿POR QUÉ ES CORRECTO?**  
Delimitan cuándo se acepta esa funcionalidad concreta.

**TECHNICAL ENGLISH**  
Conditions used to determine whether a work item is acceptable.

**SIMPLE ENGLISH**  
Conditions that must be met to accept a feature.

---

### 028. Test Environment

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-028-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Environment  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Environment  
**Traducción:** Entorno de pruebas

**CONCEPTO**  
Configuración de hardware, software, datos, red y dependencias utilizada para probar.

**EJEMPLO PRÁCTICO**  
Servidor QA con una base de datos de prueba.

**TECHNICAL ENGLISH**  
A configured setting of systems, software, data, and dependencies for testing.

**SIMPLE ENGLISH**  
The setup where tests are performed.

#### QA-028-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué está configurando?

**ESCENARIO PRÁCTICO**  
El equipo prepara navegador, servidor, base de datos y servicios simulados para ejecutar casos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Environment  
**Traducción:** Entorno de pruebas

**CONCEPTO**  
Configuración de hardware, software, datos, red y dependencias utilizada para probar.

**¿POR QUÉ ES CORRECTO?**  
Son los recursos y condiciones donde se realizan las pruebas.

**TECHNICAL ENGLISH**  
A configured setting of systems, software, data, and dependencies for testing.

**SIMPLE ENGLISH**  
The setup where tests are performed.

---

### 029. Test Data

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-029-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Data  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Data  
**Traducción:** Datos de prueba

**CONCEPTO**  
Valores y conjuntos de información utilizados como entradas o estado para las pruebas.

**EJEMPLO PRÁCTICO**  
Correos válidos e inválidos ficticios.

**TECHNICAL ENGLISH**  
Data selected or created to support test execution and evaluation.

**SIMPLE ENGLISH**  
Information used to run tests.

#### QA-029-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué está creando?

**ESCENARIO PRÁCTICO**  
QA prepara usuarios con distintos roles y pedidos en varios estados para ejecutar casos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Data  
**Traducción:** Datos de prueba

**CONCEPTO**  
Valores y conjuntos de información utilizados como entradas o estado para las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Son datos de entrada o estado necesarios para los casos.

**TECHNICAL ENGLISH**  
Data selected or created to support test execution and evaluation.

**SIMPLE ENGLISH**  
Information used to run tests.

---

### 030. Traceability

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-030-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Traceability  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Traceability  
**Traducción:** Trazabilidad

**CONCEPTO**  
Capacidad de relacionar elementos del trabajo, como requisitos, pruebas, resultados y defectos.

**EJEMPLO PRÁCTICO**  
Vincular REQ-01 con TC-01 y BUG-07.

**TECHNICAL ENGLISH**  
The ability to establish and follow relationships between work products.

**SIMPLE ENGLISH**  
Being able to link requirements, tests, and results.

#### QA-030-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué capacidad tiene?

**ESCENARIO PRÁCTICO**  
Al cambiar un requisito, QA localiza todos los casos y defectos asociados gracias a sus vínculos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Traceability  
**Traducción:** Trazabilidad

**CONCEPTO**  
Capacidad de relacionar elementos del trabajo, como requisitos, pruebas, resultados y defectos.

**¿POR QUÉ ES CORRECTO?**  
Las relaciones permiten seguir el impacto entre artefactos.

**TECHNICAL ENGLISH**  
The ability to establish and follow relationships between work products.

**SIMPLE ENGLISH**  
Being able to link requirements, tests, and results.

---

### 031. Test Condition

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-031-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Condition  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Condition  
**Traducción:** Condición de prueba

**CONCEPTO**  
Aspecto verificable de un objeto de prueba identificado para ser evaluado.

**EJEMPLO PRÁCTICO**  
El bloqueo tras varios intentos fallidos.

**TECHNICAL ENGLISH**  
A testable aspect of a test object selected for evaluation.

**SIMPLE ENGLISH**  
Something specific that needs to be checked.

#### QA-031-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué identificó?

**ESCENARIO PRÁCTICO**  
Al analizar requisitos, QA identifica «validación de saldo disponible» como aspecto verificable, antes de diseñar entradas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Condition  
**Traducción:** Condición de prueba

**CONCEPTO**  
Aspecto verificable de un objeto de prueba identificado para ser evaluado.

**¿POR QUÉ ES CORRECTO?**  
Es un aspecto a probar, previo al caso concreto.

**TECHNICAL ENGLISH**  
A testable aspect of a test object selected for evaluation.

**SIMPLE ENGLISH**  
Something specific that needs to be checked.

---

### 032. Test Coverage

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-032-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Test Coverage  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Coverage  
**Traducción:** Cobertura de pruebas

**CONCEPTO**  
Grado en que se ejercitan los elementos de cobertura definidos para las pruebas.

**EJEMPLO PRÁCTICO**  
Se probaron 8 de 10 requisitos.

**TECHNICAL ENGLISH**  
The extent to which specified coverage items are exercised by tests.

**SIMPLE ENGLISH**  
How much of what should be tested is covered by tests.

#### QA-032-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué mide el 80 %?

**ESCENARIO PRÁCTICO**  
Un informe indica que se ejecutaron pruebas sobre 12 de 15 reglas identificadas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Coverage  
**Traducción:** Cobertura de pruebas

**CONCEPTO**  
Grado en que se ejercitan los elementos de cobertura definidos para las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Relaciona elementos ejercitados con el conjunto definido.

**TECHNICAL ENGLISH**  
The extent to which specified coverage items are exercised by tests.

**SIMPLE ENGLISH**  
How much of what should be tested is covered by tests.

---

### 033. Reproducibility

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Artifacts

#### QA-033-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Título:** Reproducibility  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Reproducibility  
**Traducción:** Reproducibilidad

**CONCEPTO**  
Capacidad de volver a obtener un resultado o problema bajo condiciones definidas.

**EJEMPLO PRÁCTICO**  
Repetir el mismo fallo en cada intento.

**TECHNICAL ENGLISH**  
The ability to reproduce an observed outcome under defined conditions.

**SIMPLE ENGLISH**  
How consistently a result can be produced again.

#### QA-033-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Artifacts  
**Categoría:** TEST ARTIFACT / CONCEPT  
**Pregunta:** ¿Qué característica se demuestra?

**ESCENARIO PRÁCTICO**  
Dos testers siguen las mismas instrucciones en entornos equivalentes y ambos observan el defecto.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Reproducibility  
**Traducción:** Reproducibilidad

**CONCEPTO**  
Capacidad de volver a obtener un resultado o problema bajo condiciones definidas.

**¿POR QUÉ ES CORRECTO?**  
El problema puede observarse nuevamente bajo condiciones conocidas.

**TECHNICAL ENGLISH**  
The ability to reproduce an observed outcome under defined conditions.

**SIMPLE ENGLISH**  
How consistently a result can be produced again.

---


## Niveles, alcance y objetivos de prueba

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 034. Unit Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-034-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Unit Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Unit Testing  
**Traducción:** Pruebas unitarias

**CONCEPTO**  
Pruebas de unidades pequeñas de código, normalmente aisladas; se solapan con component testing.

**EJEMPLO PRÁCTICO**  
Probar una función que suma impuestos.

**TECHNICAL ENGLISH**  
Testing small individual code units, typically in isolation.

**SIMPLE ENGLISH**  
Testing a small piece of code on its own.

#### QA-034-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué nombre común reciben estas pruebas de código pequeño?

**ESCENARIO PRÁCTICO**  
El desarrollador prueba una única función de redondeo sin base de datos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Unit Testing  
**Traducción:** Pruebas unitarias

**CONCEPTO**  
Pruebas de unidades pequeñas de código, normalmente aisladas; se solapan con component testing.

**¿POR QUÉ ES CORRECTO?**  
Se verifica una unidad aislada; unit y component pueden ser sinónimos.

**TECHNICAL ENGLISH**  
Testing small individual code units, typically in isolation.

**SIMPLE ENGLISH**  
Testing a small piece of code on its own.

---

### 035. Component Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-035-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Component Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Component Testing  
**Traducción:** Pruebas de componentes

**CONCEPTO**  
Evaluación de componentes individuales, normalmente aislados del resto del sistema.

**EJEMPLO PRÁCTICO**  
Probar el módulo de cálculo con dependencias simuladas.

**TECHNICAL ENGLISH**  
Testing individual components separately from the rest of a system.

**SIMPLE ENGLISH**  
Testing one component on its own.

#### QA-035-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué nivel es?

**ESCENARIO PRÁCTICO**  
Según la clasificación ISTQB, QA evalúa un módulo individual sin integrar los demás.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Component Testing  
**Traducción:** Pruebas de componentes

**CONCEPTO**  
Evaluación de componentes individuales, normalmente aislados del resto del sistema.

**¿POR QUÉ ES CORRECTO?**  
Es el nivel de componentes; también suele llamarse unit testing.

**TECHNICAL ENGLISH**  
Testing individual components separately from the rest of a system.

**SIMPLE ENGLISH**  
Testing one component on its own.

---

### 036. Integration Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-036-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Integration Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Integration Testing  
**Traducción:** Pruebas de integración

**CONCEPTO**  
Pruebas centradas en interfaces e interacciones entre componentes o sistemas.

**EJEMPLO PRÁCTICO**  
Verificar el intercambio entre catálogo y carrito.

**TECHNICAL ENGLISH**  
Testing interactions and interfaces between integrated components or systems.

**SIMPLE ENGLISH**  
Checking whether connected parts work together.

#### QA-036-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué enfoque por nivel aplica?

**ESCENARIO PRÁCTICO**  
El equipo comprueba que el servicio de pedidos envía correctamente datos al servicio de inventario.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Integration Testing  
**Traducción:** Pruebas de integración

**CONCEPTO**  
Pruebas centradas en interfaces e interacciones entre componentes o sistemas.

**¿POR QUÉ ES CORRECTO?**  
Se evalúa la interacción entre partes conectadas.

**TECHNICAL ENGLISH**  
Testing interactions and interfaces between integrated components or systems.

**SIMPLE ENGLISH**  
Checking whether connected parts work together.

---

### 037. System Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-037-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** System Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** System Testing  
**Traducción:** Pruebas de sistema

**CONCEPTO**  
Evaluación del comportamiento del sistema completo frente a sus requisitos.

**EJEMPLO PRÁCTICO**  
Verificar las funciones de una aplicación integrada.

**TECHNICAL ENGLISH**  
Testing the behavior of a complete system against its requirements.

**SIMPLE ENGLISH**  
Testing the whole system as a product.

#### QA-037-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué nivel es?

**ESCENARIO PRÁCTICO**  
QA evalúa el producto instalado completo, incluyendo funciones y rendimiento, sin limitarse a una interfaz.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** System Testing  
**Traducción:** Pruebas de sistema

**CONCEPTO**  
Evaluación del comportamiento del sistema completo frente a sus requisitos.

**¿POR QUÉ ES CORRECTO?**  
El objeto de prueba es el sistema integrado completo.

**TECHNICAL ENGLISH**  
Testing the behavior of a complete system against its requirements.

**SIMPLE ENGLISH**  
Testing the whole system as a product.

---

### 038. Acceptance Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-038-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Acceptance Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Acceptance Testing  
**Traducción:** Pruebas de aceptación

**CONCEPTO**  
Evaluación de si el sistema satisface necesidades y criterios que permiten aceptarlo.

**EJEMPLO PRÁCTICO**  
El cliente decide si una versión satisface el contrato.

**TECHNICAL ENGLISH**  
Testing to determine whether a system is acceptable for its intended use.

**SIMPLE ENGLISH**  
Checking whether a product is ready to be accepted.

#### QA-038-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué nivel de prueba realizan en general?

**ESCENARIO PRÁCTICO**  
Antes de aceptar una entrega, representantes verifican condiciones de negocio y operación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Acceptance Testing  
**Traducción:** Pruebas de aceptación

**CONCEPTO**  
Evaluación de si el sistema satisface necesidades y criterios que permiten aceptarlo.

**¿POR QUÉ ES CORRECTO?**  
Busca evidencias para una decisión de aceptación.

**TECHNICAL ENGLISH**  
Testing to determine whether a system is acceptable for its intended use.

**SIMPLE ENGLISH**  
Checking whether a product is ready to be accepted.

---

### 039. End-to-end Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Levels and Scope

#### QA-039-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** End-to-end Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** End-to-end Testing  
**Traducción:** Pruebas de extremo a extremo

**CONCEPTO**  
Pruebas de un flujo completo, desde su inicio hasta su resultado final, incluyendo dependencias relevantes.

**EJEMPLO PRÁCTICO**  
Crear un pedido, pagarlo y verificar su entrega.

**TECHNICAL ENGLISH**  
Testing a complete business flow across relevant integrated parts.

**SIMPLE ENGLISH**  
Testing a full process from start to finish.

#### QA-039-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué alcance de prueba tiene?

**ESCENARIO PRÁCTICO**  
Se registra un cliente, se compra un producto y se comprueba que la factura llega al correo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** End-to-end Testing  
**Traducción:** Pruebas de extremo a extremo

**CONCEPTO**  
Pruebas de un flujo completo, desde su inicio hasta su resultado final, incluyendo dependencias relevantes.

**¿POR QUÉ ES CORRECTO?**  
Recorre el proceso completo y sus integraciones.

**TECHNICAL ENGLISH**  
Testing a complete business flow across relevant integrated parts.

**SIMPLE ENGLISH**  
Testing a full process from start to finish.

---

### 040. UAT

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-040-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** UAT  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** UAT  
**Traducción:** Pruebas de aceptación de usuario
**Nombre completo:** User Acceptance Testing

**CONCEPTO**  
Pruebas en las que usuarios o representantes comprueban que el sistema satisface sus necesidades.

**EJEMPLO PRÁCTICO**  
Cajeros prueban una nueva pantalla de ventas.

**TECHNICAL ENGLISH**  
Acceptance testing focused on intended users and their business needs.

**SIMPLE ENGLISH**  
Users check whether the software meets their needs.

#### QA-040-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué modalidad de aceptación realizan?

**ESCENARIO PRÁCTICO**  
Los empleados que usarán una aplicación ejecutan sus tareas habituales para decidir si les sirve.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** UAT  
**Traducción:** Pruebas de aceptación de usuario
**Nombre completo:** User Acceptance Testing

**CONCEPTO**  
Pruebas en las que usuarios o representantes comprueban que el sistema satisface sus necesidades.

**¿POR QUÉ ES CORRECTO?**  
La evaluación se centra en usuarios y sus necesidades reales.

**TECHNICAL ENGLISH**  
Acceptance testing focused on intended users and their business needs.

**SIMPLE ENGLISH**  
Users check whether the software meets their needs.

---

### 041. Smoke Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-041-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Smoke Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Smoke Testing  
**Traducción:** Pruebas de humo

**CONCEPTO**  
Conjunto breve de comprobaciones básicas para decidir si una versión merece pruebas más profundas.

**EJEMPLO PRÁCTICO**  
Comprobar inicio, login y navegación tras instalar.

**TECHNICAL ENGLISH**  
Broad, shallow checks of critical functions to assess build testability.

**SIMPLE ENGLISH**  
Quick checks to see if a build is ready for more testing.

#### QA-041-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué realiza?

**ESCENARIO PRÁCTICO**  
Tras recibir una versión nueva, QA verifica que abre y que las funciones esenciales responden antes de comenzar la suite completa.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Smoke Testing  
**Traducción:** Pruebas de humo

**CONCEPTO**  
Conjunto breve de comprobaciones básicas para decidir si una versión merece pruebas más profundas.

**¿POR QUÉ ES CORRECTO?**  
Comprueba rápidamente la viabilidad general de la versión.

**TECHNICAL ENGLISH**  
Broad, shallow checks of critical functions to assess build testability.

**SIMPLE ENGLISH**  
Quick checks to see if a build is ready for more testing.

---

### 042. Sanity Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-042-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Sanity Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Sanity Testing  
**Traducción:** Pruebas rápidas focalizadas

**CONCEPTO**  
Comprobación breve y acotada de un área modificada para valorar si funciona razonablemente; uso variable entre equipos.

**EJEMPLO PRÁCTICO**  
Comprobar filtros básicos tras modificar búsquedas.

**TECHNICAL ENGLISH**  
A narrow, quick check of a specific changed area; usage varies by team.

**SIMPLE ENGLISH**  
A quick check of a small changed area.

#### QA-042-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué nombre habitual recibe?

**ESCENARIO PRÁCTICO**  
Tras un ajuste menor en el catálogo, QA revisa rápidamente filtros y ordenamiento para decidir si vale la pena profundizar.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Sanity Testing  
**Traducción:** Pruebas rápidas focalizadas

**CONCEPTO**  
Comprobación breve y acotada de un área modificada para valorar si funciona razonablemente; uso variable entre equipos.

**¿POR QUÉ ES CORRECTO?**  
Es una revisión focalizada, no una comprobación amplia de todo el build; el término varía.

**TECHNICAL ENGLISH**  
A narrow, quick check of a specific changed area; usage varies by team.

**SIMPLE ENGLISH**  
A quick check of a small changed area.

---

### 043. Regression Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-043-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Regression Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Regression Testing  
**Traducción:** Pruebas de regresión

**CONCEPTO**  
Pruebas que buscan efectos adversos de cambios en funciones existentes, incluso en áreas relacionadas.

**EJEMPLO PRÁCTICO**  
Después de cambiar pagos, comprobar cupones y facturas.

**TECHNICAL ENGLISH**  
Testing for unintended effects of changes on existing behavior.

**SIMPLE ENGLISH**  
Checking that changes did not break existing features.

#### QA-043-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué realiza?

**ESCENARIO PRÁCTICO**  
Se modifica el inicio de sesión y QA vuelve a probar recuperación de contraseña y perfiles, que funcionaban antes.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Regression Testing  
**Traducción:** Pruebas de regresión

**CONCEPTO**  
Pruebas que buscan efectos adversos de cambios en funciones existentes, incluso en áreas relacionadas.

**¿POR QUÉ ES CORRECTO?**  
Busca consecuencias no deseadas del cambio, no solo confirmar la reparación.

**TECHNICAL ENGLISH**  
Testing for unintended effects of changes on existing behavior.

**SIMPLE ENGLISH**  
Checking that changes did not break existing features.

---

### 044. Retesting

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-044-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Retesting  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Retesting  
**Traducción:** Reprueba / prueba de confirmación

**CONCEPTO**  
Reejecución dirigida a comprobar que un defecto concreto fue corregido; confirmation testing es el término recomendado.

**EJEMPLO PRÁCTICO**  
Repetir el caso que duplicaba cobros.

**TECHNICAL ENGLISH**  
Testing performed to confirm that a reported defect has been fixed.

**SIMPLE ENGLISH**  
Checking again to see if a specific bug is fixed.

#### QA-044-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué término habitual usa el equipo para esta reprueba?

**ESCENARIO PRÁCTICO**  
Después de una corrección, QA reproduce exactamente los pasos del defecto y verifica que ya no ocurre.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Retesting  
**Traducción:** Reprueba / prueba de confirmación

**CONCEPTO**  
Reejecución dirigida a comprobar que un defecto concreto fue corregido; confirmation testing es el término recomendado.

**¿POR QUÉ ES CORRECTO?**  
Se comprueba una reparación concreta; también se llama confirmation testing.

**TECHNICAL ENGLISH**  
Testing performed to confirm that a reported defect has been fixed.

**SIMPLE ENGLISH**  
Checking again to see if a specific bug is fixed.

---

### 045. Functional Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Levels and Scope

#### QA-045-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Título:** Functional Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Functional Testing  
**Traducción:** Pruebas funcionales

**CONCEPTO**  
Evaluación de las funciones que el sistema debe proporcionar.

**EJEMPLO PRÁCTICO**  
Verificar que se puede cancelar un pedido permitido.

**TECHNICAL ENGLISH**  
Testing the functions a system is required to perform.

**SIMPLE ENGLISH**  
Checking what the software does.

#### QA-045-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Levels and Scope  
**Categoría:** TEST LEVEL / TYPE / PURPOSE  
**Pregunta:** ¿Qué tipo de prueba es según su objetivo?

**ESCENARIO PRÁCTICO**  
QA comprueba si el sistema aplica correctamente la regla de descuento por membresía.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Functional Testing  
**Traducción:** Pruebas funcionales

**CONCEPTO**  
Evaluación de las funciones que el sistema debe proporcionar.

**¿POR QUÉ ES CORRECTO?**  
Evalúa el comportamiento funcional requerido.

**TECHNICAL ENGLISH**  
Testing the functions a system is required to perform.

**SIMPLE ENGLISH**  
Checking what the software does.

---


## Tipos de prueba y enfoques

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 046. Non-functional Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Types and Approaches

#### QA-046-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Non-functional Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Non-functional Testing  
**Traducción:** Pruebas no funcionales

**CONCEPTO**  
Evaluación de características de calidad distintas de la funcionalidad, como rendimiento o facilidad de uso.

**EJEMPLO PRÁCTICO**  
Medir la rapidez de búsqueda.

**TECHNICAL ENGLISH**  
Testing quality characteristics other than functional behavior.

**SIMPLE ENGLISH**  
Checking how well the system works, not just what it does.

#### QA-046-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué categoría agrupa estas pruebas?

**ESCENARIO PRÁCTICO**  
QA evalúa tiempos de respuesta, seguridad y facilidad de uso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Non-functional Testing  
**Traducción:** Pruebas no funcionales

**CONCEPTO**  
Evaluación de características de calidad distintas de la funcionalidad, como rendimiento o facilidad de uso.

**¿POR QUÉ ES CORRECTO?**  
Se evalúan atributos de calidad, no únicamente funciones.

**TECHNICAL ENGLISH**  
Testing quality characteristics other than functional behavior.

**SIMPLE ENGLISH**  
Checking how well the system works, not just what it does.

---

### 047. Performance Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-047-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Performance Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Performance Testing  
**Traducción:** Pruebas de rendimiento

**CONCEPTO**  
Evaluación de tiempos de respuesta, capacidad de procesamiento y uso de recursos bajo condiciones definidas.

**EJEMPLO PRÁCTICO**  
Medir el tiempo de carga de un catálogo.

**TECHNICAL ENGLISH**  
Testing response times, throughput, and resource use under defined conditions.

**SIMPLE ENGLISH**  
Checking how fast and efficient a system is.

#### QA-047-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué disciplina aplica?

**ESCENARIO PRÁCTICO**  
QA registra latencia, solicitudes por segundo y consumo de CPU durante varios escenarios.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Performance Testing  
**Traducción:** Pruebas de rendimiento

**CONCEPTO**  
Evaluación de tiempos de respuesta, capacidad de procesamiento y uso de recursos bajo condiciones definidas.

**¿POR QUÉ ES CORRECTO?**  
Estudia el comportamiento temporal y uso de recursos.

**TECHNICAL ENGLISH**  
Testing response times, throughput, and resource use under defined conditions.

**SIMPLE ENGLISH**  
Checking how fast and efficient a system is.

---

### 048. Load Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-048-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Load Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Load Testing  
**Traducción:** Pruebas de carga

**CONCEPTO**  
Evaluación del comportamiento del sistema bajo cargas de trabajo previstas o especificadas.

**EJEMPLO PRÁCTICO**  
Simular 500 compradores simultáneos previstos.

**TECHNICAL ENGLISH**  
Performance testing under specified or anticipated workloads.

**SIMPLE ENGLISH**  
Checking how a system works under expected traffic.

#### QA-048-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué modalidad realiza?

**ESCENARIO PRÁCTICO**  
El negocio espera 1.000 usuarios simultáneos; QA reproduce ese volumen y mide la latencia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Load Testing  
**Traducción:** Pruebas de carga

**CONCEPTO**  
Evaluación del comportamiento del sistema bajo cargas de trabajo previstas o especificadas.

**¿POR QUÉ ES CORRECTO?**  
Se utiliza una carga esperada o especificada, no se busca necesariamente superar la capacidad.

**TECHNICAL ENGLISH**  
Performance testing under specified or anticipated workloads.

**SIMPLE ENGLISH**  
Checking how a system works under expected traffic.

---

### 049. Stress Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-049-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Stress Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Stress Testing  
**Traducción:** Pruebas de estrés

**CONCEPTO**  
Evaluación bajo condiciones que exceden límites previstos o reducen recursos para conocer comportamiento y recuperación.

**EJEMPLO PRÁCTICO**  
Aumentar tráfico hasta superar la capacidad.

**TECHNICAL ENGLISH**  
Testing behavior under workloads or resource constraints beyond normal limits.

**SIMPLE ENGLISH**  
Checking what happens when a system is pushed beyond its limits.

#### QA-049-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué prueba es?

**ESCENARIO PRÁCTICO**  
QA incrementa usuarios muy por encima del máximo previsto para observar degradación y recuperación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Stress Testing  
**Traducción:** Pruebas de estrés

**CONCEPTO**  
Evaluación bajo condiciones que exceden límites previstos o reducen recursos para conocer comportamiento y recuperación.

**¿POR QUÉ ES CORRECTO?**  
Se exceden los límites normales deliberadamente.

**TECHNICAL ENGLISH**  
Testing behavior under workloads or resource constraints beyond normal limits.

**SIMPLE ENGLISH**  
Checking what happens when a system is pushed beyond its limits.

---

### 050. Security Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-050-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Security Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Security Testing  
**Traducción:** Pruebas de seguridad

**CONCEPTO**  
Evaluación de la capacidad de proteger datos y funciones frente a accesos, cambios o usos no autorizados.

**EJEMPLO PRÁCTICO**  
Verificar que un usuario no puede ver pedidos ajenos.

**TECHNICAL ENGLISH**  
Testing protection of information and functions against unauthorized actions.

**SIMPLE ENGLISH**  
Checking whether a system protects its data and access.

#### QA-050-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué categoría aplica?

**ESCENARIO PRÁCTICO**  
En un entorno autorizado, QA verifica controles de acceso, manejo de sesiones y protección de datos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Security Testing  
**Traducción:** Pruebas de seguridad

**CONCEPTO**  
Evaluación de la capacidad de proteger datos y funciones frente a accesos, cambios o usos no autorizados.

**¿POR QUÉ ES CORRECTO?**  
El objetivo es evaluar las protecciones del sistema.

**TECHNICAL ENGLISH**  
Testing protection of information and functions against unauthorized actions.

**SIMPLE ENGLISH**  
Checking whether a system protects its data and access.

---

### 051. Usability Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-051-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Usability Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Usability Testing  
**Traducción:** Pruebas de usabilidad

**CONCEPTO**  
Evaluación de la facilidad y eficacia con que usuarios completan tareas en un contexto definido.

**EJEMPLO PRÁCTICO**  
Observar a usuarios crear una cuenta.

**TECHNICAL ENGLISH**  
Testing how effectively and easily intended users can perform tasks.

**SIMPLE ENGLISH**  
Checking how easy a product is to use.

#### QA-051-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué evalúa?

**ESCENARIO PRÁCTICO**  
Usuarios nuevos intentan realizar una compra y QA registra obstáculos y tiempo para completar la tarea.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Usability Testing  
**Traducción:** Pruebas de usabilidad

**CONCEPTO**  
Evaluación de la facilidad y eficacia con que usuarios completan tareas en un contexto definido.

**¿POR QUÉ ES CORRECTO?**  
Se centra en la experiencia de uso y facilidad para cumplir tareas.

**TECHNICAL ENGLISH**  
Testing how effectively and easily intended users can perform tasks.

**SIMPLE ENGLISH**  
Checking how easy a product is to use.

---

### 052. Accessibility Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-052-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Accessibility Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Accessibility Testing  
**Traducción:** Pruebas de accesibilidad

**CONCEPTO**  
Evaluación de que personas con distintas capacidades puedan percibir, comprender y operar el producto.

**EJEMPLO PRÁCTICO**  
Navegar mediante teclado y lector de pantalla.

**TECHNICAL ENGLISH**  
Testing whether people with diverse abilities can access and use a product.

**SIMPLE ENGLISH**  
Checking whether people with disabilities can use a product.

#### QA-052-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué tipo de prueba realiza?

**ESCENARIO PRÁCTICO**  
QA verifica etiquetas para lectores de pantalla, contraste y acceso al formulario sin ratón.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Accessibility Testing  
**Traducción:** Pruebas de accesibilidad

**CONCEPTO**  
Evaluación de que personas con distintas capacidades puedan percibir, comprender y operar el producto.

**¿POR QUÉ ES CORRECTO?**  
Evalúa barreras de acceso para personas con distintas capacidades.

**TECHNICAL ENGLISH**  
Testing whether people with diverse abilities can access and use a product.

**SIMPLE ENGLISH**  
Checking whether people with disabilities can use a product.

---

### 053. Compatibility Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-053-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Compatibility Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Compatibility Testing  
**Traducción:** Pruebas de compatibilidad

**CONCEPTO**  
Evaluación de que el producto funciona en entornos previstos o junto a otros productos.

**EJEMPLO PRÁCTICO**  
Probar la app en versiones soportadas de Android.

**TECHNICAL ENGLISH**  
Testing operation across specified environments or alongside other products.

**SIMPLE ENGLISH**  
Checking whether software works with different systems or environments.

#### QA-053-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué categoría amplia aplica?

**ESCENARIO PRÁCTICO**  
QA verifica la aplicación con diferentes sistemas operativos, dispositivos y versiones de dependencias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Compatibility Testing  
**Traducción:** Pruebas de compatibilidad

**CONCEPTO**  
Evaluación de que el producto funciona en entornos previstos o junto a otros productos.

**¿POR QUÉ ES CORRECTO?**  
Comprueba funcionamiento en combinaciones de entornos.

**TECHNICAL ENGLISH**  
Testing operation across specified environments or alongside other products.

**SIMPLE ENGLISH**  
Checking whether software works with different systems or environments.

---

### 054. Cross-browser Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-054-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Cross-browser Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Cross-browser Testing  
**Traducción:** Pruebas entre navegadores

**CONCEPTO**  
Evaluación del comportamiento de una aplicación web en diferentes navegadores y versiones soportadas.

**EJEMPLO PRÁCTICO**  
Probar un formulario en Firefox y Chrome.

**TECHNICAL ENGLISH**  
Testing web application behavior across supported browsers and versions.

**SIMPLE ENGLISH**  
Checking that a website works in different browsers.

#### QA-054-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque específico usa?

**ESCENARIO PRÁCTICO**  
El mismo flujo funciona en Chrome pero falla en Safari; QA compara ambos y Edge.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Cross-browser Testing  
**Traducción:** Pruebas entre navegadores

**CONCEPTO**  
Evaluación del comportamiento de una aplicación web en diferentes navegadores y versiones soportadas.

**¿POR QUÉ ES CORRECTO?**  
La variable que cambia es el navegador.

**TECHNICAL ENGLISH**  
Testing web application behavior across supported browsers and versions.

**SIMPLE ENGLISH**  
Checking that a website works in different browsers.

---

### 055. Responsive Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-055-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Responsive Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Responsive Testing  
**Traducción:** Pruebas de diseño adaptable

**CONCEPTO**  
Evaluación de que la interfaz se ajusta y sigue siendo usable en diferentes tamaños y orientaciones de pantalla.

**EJEMPLO PRÁCTICO**  
Comprobar un menú en móvil y escritorio.

**TECHNICAL ENGLISH**  
Testing layout and usability across viewport sizes and orientations.

**SIMPLE ENGLISH**  
Checking whether a layout adapts to different screen sizes.

#### QA-055-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué evalúa?

**ESCENARIO PRÁCTICO**  
QA reduce el ancho de la ventana y verifica que no se corten controles ni aparezca desplazamiento horizontal indebido.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Responsive Testing  
**Traducción:** Pruebas de diseño adaptable

**CONCEPTO**  
Evaluación de que la interfaz se ajusta y sigue siendo usable en diferentes tamaños y orientaciones de pantalla.

**¿POR QUÉ ES CORRECTO?**  
Se centra en la adaptación visual al tamaño de pantalla.

**TECHNICAL ENGLISH**  
Testing layout and usability across viewport sizes and orientations.

**SIMPLE ENGLISH**  
Checking whether a layout adapts to different screen sizes.

---

### 056. Localization Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-056-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Localization Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Localization Testing  
**Traducción:** Pruebas de localización

**CONCEPTO**  
Evaluación de la adecuación de un producto a un idioma, región o cultura específicos.

**EJEMPLO PRÁCTICO**  
Validar COP y fechas colombianas.

**TECHNICAL ENGLISH**  
Testing adaptation to a target language, locale, and culture.

**SIMPLE ENGLISH**  
Checking that a product fits a specific language and region.

#### QA-056-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué realiza?

**ESCENARIO PRÁCTICO**  
QA revisa traducciones, separadores decimales, moneda y formatos de fecha para Colombia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Localization Testing  
**Traducción:** Pruebas de localización

**CONCEPTO**  
Evaluación de la adecuación de un producto a un idioma, región o cultura específicos.

**¿POR QUÉ ES CORRECTO?**  
Comprueba la adaptación a una configuración regional concreta.

**TECHNICAL ENGLISH**  
Testing adaptation to a target language, locale, and culture.

**SIMPLE ENGLISH**  
Checking that a product fits a specific language and region.

---

### 057. Exploratory Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Types and Approaches

#### QA-057-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Exploratory Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Exploratory Testing  
**Traducción:** Pruebas exploratorias

**CONCEPTO**  
Enfoque donde aprendizaje, diseño y ejecución de pruebas se retroalimentan durante la actividad.

**EJEMPLO PRÁCTICO**  
Explorar filtros tras observar resultados inesperados.

**TECHNICAL ENGLISH**  
Testing in which learning, design, and execution inform each other.

**SIMPLE ENGLISH**  
Learning about software while designing and running tests.

#### QA-057-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
QA comienza con una misión, descubre comportamientos nuevos y diseña siguientes pruebas según lo observado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Exploratory Testing  
**Traducción:** Pruebas exploratorias

**CONCEPTO**  
Enfoque donde aprendizaje, diseño y ejecución de pruebas se retroalimentan durante la actividad.

**¿POR QUÉ ES CORRECTO?**  
Las pruebas evolucionan con el aprendizaje durante la ejecución.

**TECHNICAL ENGLISH**  
Testing in which learning, design, and execution inform each other.

**SIMPLE ENGLISH**  
Learning about software while designing and running tests.

---

### 058. Ad Hoc Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-058-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Ad Hoc Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Ad Hoc Testing  
**Traducción:** Pruebas ad hoc

**CONCEPTO**  
Pruebas informales realizadas sin un procedimiento previamente definido; el término puede variar por equipo.

**EJEMPLO PRÁCTICO**  
Comprobar botones espontáneamente tras una demo.

**TECHNICAL ENGLISH**  
Informal testing without a predefined structured procedure.

**SIMPLE ENGLISH**  
Informal testing without a written plan or script.

#### QA-058-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque informal usa?

**ESCENARIO PRÁCTICO**  
Un tester dispone de unos minutos y prueba acciones espontáneas sin misión, guion ni estructura definida.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Ad Hoc Testing  
**Traducción:** Pruebas ad hoc

**CONCEPTO**  
Pruebas informales realizadas sin un procedimiento previamente definido; el término puede variar por equipo.

**¿POR QUÉ ES CORRECTO?**  
No hay procedimiento definido; no implica que toda exploración carezca de estructura.

**TECHNICAL ENGLISH**  
Informal testing without a predefined structured procedure.

**SIMPLE ENGLISH**  
Informal testing without a written plan or script.

---

### 059. Scripted Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-059-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Scripted Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Scripted Testing  
**Traducción:** Pruebas con guion

**CONCEPTO**  
Ejecución de pruebas siguiendo instrucciones o casos previamente definidos.

**EJEMPLO PRÁCTICO**  
Ejecutar un caso documentado de registro.

**TECHNICAL ENGLISH**  
Testing performed by following predefined test procedures.

**SIMPLE ENGLISH**  
Testing by following prepared instructions.

#### QA-059-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque emplea?

**ESCENARIO PRÁCTICO**  
QA sigue exactamente un documento de 12 pasos con datos y resultados esperados.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Scripted Testing  
**Traducción:** Pruebas con guion

**CONCEPTO**  
Ejecución de pruebas siguiendo instrucciones o casos previamente definidos.

**¿POR QUÉ ES CORRECTO?**  
Las acciones están definidas antes de la ejecución.

**TECHNICAL ENGLISH**  
Testing performed by following predefined test procedures.

**SIMPLE ENGLISH**  
Testing by following prepared instructions.

---

### 060. Black-box Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Types and Approaches

#### QA-060-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Black-box Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Black-box Testing  
**Traducción:** Pruebas de caja negra

**CONCEPTO**  
Pruebas basadas en comportamiento y especificaciones externas, sin usar la estructura interna para diseñarlas.

**EJEMPLO PRÁCTICO**  
Probar login con credenciales válidas e inválidas según requisitos.

**TECHNICAL ENGLISH**  
Testing based on external behavior rather than internal implementation structure.

**SIMPLE ENGLISH**  
Testing inputs and outputs without using internal code structure.

#### QA-060-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque de diseño aplica?

**ESCENARIO PRÁCTICO**  
QA solo utiliza reglas de negocio y entradas/salidas para seleccionar casos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Black-box Testing  
**Traducción:** Pruebas de caja negra

**CONCEPTO**  
Pruebas basadas en comportamiento y especificaciones externas, sin usar la estructura interna para diseñarlas.

**¿POR QUÉ ES CORRECTO?**  
La implementación interna no determina los casos.

**TECHNICAL ENGLISH**  
Testing based on external behavior rather than internal implementation structure.

**SIMPLE ENGLISH**  
Testing inputs and outputs without using internal code structure.

---

### 061. White-box Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Types and Approaches

#### QA-061-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** White-box Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** White-box Testing  
**Traducción:** Pruebas de caja blanca

**CONCEPTO**  
Pruebas diseñadas a partir de la estructura interna del objeto de prueba.

**EJEMPLO PRÁCTICO**  
Seleccionar entradas para recorrer ramas de una función.

**TECHNICAL ENGLISH**  
Testing derived from the internal structure of a test object.

**SIMPLE ENGLISH**  
Designing tests by looking at internal code or structure.

#### QA-061-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque general aplica?

**ESCENARIO PRÁCTICO**  
El tester estudia los condicionales del código y diseña casos para recorrerlos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** White-box Testing  
**Traducción:** Pruebas de caja blanca

**CONCEPTO**  
Pruebas diseñadas a partir de la estructura interna del objeto de prueba.

**¿POR QUÉ ES CORRECTO?**  
El diseño se fundamenta en la estructura interna.

**TECHNICAL ENGLISH**  
Testing derived from the internal structure of a test object.

**SIMPLE ENGLISH**  
Designing tests by looking at internal code or structure.

---

### 062. Grey-box Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-062-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Grey-box Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Grey-box Testing  
**Traducción:** Pruebas de caja gris

**CONCEPTO**  
Enfoque que combina evaluación externa con conocimiento parcial de la implementación interna.

**EJEMPLO PRÁCTICO**  
Probar API con conocimiento del modelo de datos.

**TECHNICAL ENGLISH**  
Testing external behavior informed by partial knowledge of internal implementation.

**SIMPLE ENGLISH**  
Testing from outside with some knowledge of how the system works.

#### QA-062-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué enfoque híbrido usa?

**ESCENARIO PRÁCTICO**  
QA no accede al código completo, pero usa el esquema de la base para elegir entradas de la API.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Grey-box Testing  
**Traducción:** Pruebas de caja gris

**CONCEPTO**  
Enfoque que combina evaluación externa con conocimiento parcial de la implementación interna.

**¿POR QUÉ ES CORRECTO?**  
Combina observación externa con información interna parcial.

**TECHNICAL ENGLISH**  
Testing external behavior informed by partial knowledge of internal implementation.

**SIMPLE ENGLISH**  
Testing from outside with some knowledge of how the system works.

---

### 063. Alpha Testing

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Types and Approaches

#### QA-063-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Alpha Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Alpha Testing  
**Traducción:** Pruebas alfa

**CONCEPTO**  
Pruebas de aceptación en un entorno controlado por el desarrollador, habitualmente antes de una apertura más amplia.

**EJEMPLO PRÁCTICO**  
Usuarios invitados prueban una versión en instalaciones de la empresa.

**TECHNICAL ENGLISH**  
Acceptance testing conducted in a developer-controlled environment before broader release.

**SIMPLE ENGLISH**  
Early testing in a controlled environment before wider use.

#### QA-063-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué modalidad es?

**ESCENARIO PRÁCTICO**  
Antes de distribuir una versión externamente, participantes ajenos al equipo de desarrollo la evalúan en un entorno controlado por el proveedor.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Alpha Testing  
**Traducción:** Pruebas alfa

**CONCEPTO**  
Pruebas de aceptación en un entorno controlado por el desarrollador, habitualmente antes de una apertura más amplia.

**¿POR QUÉ ES CORRECTO?**  
El contexto controlado por el proveedor distingue la modalidad de beta.

**TECHNICAL ENGLISH**  
Acceptance testing conducted in a developer-controlled environment before broader release.

**SIMPLE ENGLISH**  
Early testing in a controlled environment before wider use.

---

### 064. Beta Testing

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Types and Approaches

#### QA-064-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Beta Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Beta Testing  
**Traducción:** Pruebas beta

**CONCEPTO**  
Pruebas de aceptación realizadas por usuarios potenciales en sus propios contextos antes del lanzamiento general.

**EJEMPLO PRÁCTICO**  
Jugadores invitados prueban una versión desde casa.

**TECHNICAL ENGLISH**  
Acceptance testing by potential users in their own operating environments before general release.

**SIMPLE ENGLISH**  
Real users try a pre-release product in their own environment.

#### QA-064-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué modalidad aplica?

**ESCENARIO PRÁCTICO**  
Un estudio entrega una versión preliminar a jugadores externos para usarla en sus equipos y enviar comentarios.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Beta Testing  
**Traducción:** Pruebas beta

**CONCEPTO**  
Pruebas de aceptación realizadas por usuarios potenciales en sus propios contextos antes del lanzamiento general.

**¿POR QUÉ ES CORRECTO?**  
Participantes externos usan la versión en contextos reales o propios.

**TECHNICAL ENGLISH**  
Acceptance testing by potential users in their own operating environments before general release.

**SIMPLE ENGLISH**  
Real users try a pre-release product in their own environment.

---

### 065. Mobile Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Types and Approaches

#### QA-065-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Título:** Mobile Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Mobile Testing  
**Traducción:** Pruebas móviles

**CONCEPTO**  
Evaluación de aplicaciones móviles considerando dispositivos, sistemas, redes, interrupciones y otros factores propios.

**EJEMPLO PRÁCTICO**  
Verificar una app al recibir una llamada.

**TECHNICAL ENGLISH**  
Testing mobile applications across relevant devices and mobile operating conditions.

**SIMPLE ENGLISH**  
Checking how an app works on mobile devices.

#### QA-065-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Types and Approaches  
**Categoría:** TEST TYPE / APPROACH  
**Pregunta:** ¿Qué área de pruebas realiza?

**ESCENARIO PRÁCTICO**  
QA comprueba la aplicación en Android e iOS, con cambios de red, rotación y suspensión.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Mobile Testing  
**Traducción:** Pruebas móviles

**CONCEPTO**  
Evaluación de aplicaciones móviles considerando dispositivos, sistemas, redes, interrupciones y otros factores propios.

**¿POR QUÉ ES CORRECTO?**  
Se centra en las condiciones específicas de dispositivos móviles.

**TECHNICAL ENGLISH**  
Testing mobile applications across relevant devices and mobile operating conditions.

**SIMPLE ENGLISH**  
Checking how an app works on mobile devices.

---


## Diseño de pruebas y cobertura

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 066. Test Design

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-066-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Test Design  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Design  
**Traducción:** Diseño de pruebas

**CONCEPTO**  
Actividad que transforma condiciones de prueba en casos y otros elementos necesarios para probarlas.

**EJEMPLO PRÁCTICO**  
Elegir entradas y resultados para una regla de edad.

**TECHNICAL ENGLISH**  
The activity of deriving test cases and related testware from test conditions.

**SIMPLE ENGLISH**  
Turning what needs testing into specific test cases.

#### QA-066-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Ya identificadas las condiciones, QA selecciona valores y resultados esperados para cada caso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Design  
**Traducción:** Diseño de pruebas

**CONCEPTO**  
Actividad que transforma condiciones de prueba en casos y otros elementos necesarios para probarlas.

**¿POR QUÉ ES CORRECTO?**  
Convierte aspectos a evaluar en pruebas concretas.

**TECHNICAL ENGLISH**  
The activity of deriving test cases and related testware from test conditions.

**SIMPLE ENGLISH**  
Turning what needs testing into specific test cases.

---

### 067. Equivalence Partitioning

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-067-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Equivalence Partitioning  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Equivalence Partitioning  
**Traducción:** Partición de equivalencia

**CONCEPTO**  
Técnica que divide datos en grupos cuyo comportamiento se espera equivalente y selecciona representantes de cada grupo.

**EJEMPLO PRÁCTICO**  
Para edades 18–65, probar 15, 30 y 70.

**TECHNICAL ENGLISH**  
A technique that groups inputs or other items expected to behave alike and selects representatives.

**SIMPLE ENGLISH**  
Dividing values into groups that should behave the same way.

#### QA-067-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
Un campo acepta números del 1 al 100; QA toma un valor de cada grupo: menores, válidos y mayores, sin priorizar fronteras.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Equivalence Partitioning  
**Traducción:** Partición de equivalencia

**CONCEPTO**  
Técnica que divide datos en grupos cuyo comportamiento se espera equivalente y selecciona representantes de cada grupo.

**¿POR QUÉ ES CORRECTO?**  
Selecciona representantes de clases de comportamiento equivalente.

**TECHNICAL ENGLISH**  
A technique that groups inputs or other items expected to behave alike and selects representatives.

**SIMPLE ENGLISH**  
Dividing values into groups that should behave the same way.

---

### 068. Boundary Value Analysis

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-068-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Boundary Value Analysis  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Boundary Value Analysis  
**Traducción:** Análisis de valores límite

**CONCEPTO**  
Técnica que selecciona valores en los límites de particiones ordenadas y sus vecinos según la variante.

**EJEMPLO PRÁCTICO**  
Para 1–100, probar 0, 1, 2, 99, 100 y 101.

**TECHNICAL ENGLISH**  
A technique targeting boundaries of ordered equivalence partitions and nearby values.

**SIMPLE ENGLISH**  
Testing values at and around the edges of allowed ranges.

#### QA-068-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
Para una contraseña de 8 a 20 caracteres, QA elige 7, 8, 9, 19, 20 y 21.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Boundary Value Analysis  
**Traducción:** Análisis de valores límite

**CONCEPTO**  
Técnica que selecciona valores en los límites de particiones ordenadas y sus vecinos según la variante.

**¿POR QUÉ ES CORRECTO?**  
Se seleccionan fronteras y vecinos, no solo representantes de cada clase.

**TECHNICAL ENGLISH**  
A technique targeting boundaries of ordered equivalence partitions and nearby values.

**SIMPLE ENGLISH**  
Testing values at and around the edges of allowed ranges.

---

### 069. Decision Table Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-069-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Decision Table Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Decision Table Testing  
**Traducción:** Pruebas de tablas de decisión

**CONCEPTO**  
Técnica que deriva casos de combinaciones de condiciones y sus acciones o resultados asociados.

**EJEMPLO PRÁCTICO**  
Combinar membresía y cupón para calcular descuentos.

**TECHNICAL ENGLISH**  
A technique deriving tests from combinations of conditions and corresponding actions.

**SIMPLE ENGLISH**  
Testing combinations of conditions and their outcomes.

#### QA-069-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
El descuento depende de tres condiciones booleanas; QA crea una tabla con combinaciones factibles y resultados.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Decision Table Testing  
**Traducción:** Pruebas de tablas de decisión

**CONCEPTO**  
Técnica que deriva casos de combinaciones de condiciones y sus acciones o resultados asociados.

**¿POR QUÉ ES CORRECTO?**  
Relaciona combinaciones de condiciones con acciones esperadas.

**TECHNICAL ENGLISH**  
A technique deriving tests from combinations of conditions and corresponding actions.

**SIMPLE ENGLISH**  
Testing combinations of conditions and their outcomes.

---

### 070. State Transition Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-070-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** State Transition Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** State Transition Testing  
**Traducción:** Pruebas de transición de estados

**CONCEPTO**  
Técnica que deriva pruebas de estados, eventos y transiciones válidas o inválidas.

**EJEMPLO PRÁCTICO**  
Un pedido pasa de pendiente a pagado a enviado.

**TECHNICAL ENGLISH**  
A technique deriving tests from states, events, and valid or invalid transitions.

**SIMPLE ENGLISH**  
Testing how a system moves from one state to another.

#### QA-070-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
QA modela estados de una cuenta y comprueba qué eventos permiten bloquearla, desbloquearla o rechazar cambios.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** State Transition Testing  
**Traducción:** Pruebas de transición de estados

**CONCEPTO**  
Técnica que deriva pruebas de estados, eventos y transiciones válidas o inválidas.

**¿POR QUÉ ES CORRECTO?**  
El comportamiento depende del estado previo y del evento.

**TECHNICAL ENGLISH**  
A technique deriving tests from states, events, and valid or invalid transitions.

**SIMPLE ENGLISH**  
Testing how a system moves from one state to another.

---

### 071. Use Case Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-071-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Use Case Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Use Case Testing  
**Traducción:** Pruebas de casos de uso

**CONCEPTO**  
Técnica de caja negra que deriva pruebas de los flujos de interacción entre actores y sistema descritos en casos de uso.

**EJEMPLO PRÁCTICO**  
Probar una compra exitosa, rechazada y cancelada.

**TECHNICAL ENGLISH**  
A black-box technique deriving tests from interaction flows described in use cases.

**SIMPLE ENGLISH**  
Testing different paths in a use case.

#### QA-071-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
A partir de la descripción del objetivo de un actor al reservar un vuelo, QA prueba el flujo principal y las alternativas de pago o cancelación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Use Case Testing  
**Traducción:** Pruebas de casos de uso

**CONCEPTO**  
Técnica de caja negra que deriva pruebas de los flujos de interacción entre actores y sistema descritos en casos de uso.

**¿POR QUÉ ES CORRECTO?**  
Los casos se derivan de flujos de interacción descritos, no de estados aislados.

**TECHNICAL ENGLISH**  
A black-box technique deriving tests from interaction flows described in use cases.

**SIMPLE ENGLISH**  
Testing different paths in a use case.

---

### 072. Pairwise Testing

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Design and Coverage

#### QA-072-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Pairwise Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Pairwise Testing  
**Traducción:** Pruebas por pares

**CONCEPTO**  
Técnica combinatoria que cubre cada par de valores de parámetros al menos una vez, considerando restricciones.

**EJEMPLO PRÁCTICO**  
Combinar navegador, idioma y sistema operativo por pares.

**TECHNICAL ENGLISH**  
A combinatorial technique covering every feasible pair of parameter values.

**SIMPLE ENGLISH**  
Testing every possible pair of values across parameters.

#### QA-072-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica aplica?

**ESCENARIO PRÁCTICO**  
Hay cinco parámetros de configuración; QA reduce combinaciones garantizando que cada par factible de valores aparezca en algún caso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Pairwise Testing  
**Traducción:** Pruebas por pares

**CONCEPTO**  
Técnica combinatoria que cubre cada par de valores de parámetros al menos una vez, considerando restricciones.

**¿POR QUÉ ES CORRECTO?**  
La cobertura objetivo son combinaciones de dos valores de parámetros diferentes.

**TECHNICAL ENGLISH**  
A combinatorial technique covering every feasible pair of parameter values.

**SIMPLE ENGLISH**  
Testing every possible pair of values across parameters.

---

### 073. Error Guessing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-073-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Error Guessing  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Error Guessing  
**Traducción:** Predicción de errores

**CONCEPTO**  
Técnica basada en experiencia que selecciona pruebas donde se sospecha que pueden ocurrir errores, defectos o fallos.

**EJEMPLO PRÁCTICO**  
Probar doble clic por fallos anteriores.

**TECHNICAL ENGLISH**  
An experience-based technique targeting likely errors, defects, and failures.

**SIMPLE ENGLISH**  
Using experience to guess where problems may happen.

#### QA-073-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
QA recuerda fallos recurrentes por espacios al final de un correo y prueba ese caso en una nueva pantalla.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Error Guessing  
**Traducción:** Predicción de errores

**CONCEPTO**  
Técnica basada en experiencia que selecciona pruebas donde se sospecha que pueden ocurrir errores, defectos o fallos.

**¿POR QUÉ ES CORRECTO?**  
La selección se basa en experiencia previa sobre problemas probables.

**TECHNICAL ENGLISH**  
An experience-based technique targeting likely errors, defects, and failures.

**SIMPLE ENGLISH**  
Using experience to guess where problems may happen.

---

### 074. Checklist-based Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-074-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Checklist-based Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Checklist-based Testing  
**Traducción:** Pruebas basadas en listas de verificación

**CONCEPTO**  
Técnica que utiliza una lista de elementos verificables como guía para diseñar o ejecutar pruebas.

**EJEMPLO PRÁCTICO**  
Revisar campos obligatorios, mensajes y navegación.

**TECHNICAL ENGLISH**  
An experience-based approach using a list of items to guide testing.

**SIMPLE ENGLISH**  
Using a checklist to guide what to test.

#### QA-074-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué técnica usa?

**ESCENARIO PRÁCTICO**  
QA utiliza una lista reutilizable de aspectos de formularios, sin instrucciones detalladas paso a paso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Checklist-based Testing  
**Traducción:** Pruebas basadas en listas de verificación

**CONCEPTO**  
Técnica que utiliza una lista de elementos verificables como guía para diseñar o ejecutar pruebas.

**¿POR QUÉ ES CORRECTO?**  
La lista guía aspectos a evaluar sin prescribir cada acción.

**TECHNICAL ENGLISH**  
An experience-based approach using a list of items to guide testing.

**SIMPLE ENGLISH**  
Using a checklist to guide what to test.

---

### 075. Happy Path

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-075-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Happy Path  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Happy Path  
**Traducción:** Flujo ideal

**CONCEPTO**  
Camino principal exitoso, sin errores ni excepciones, para alcanzar el objetivo del usuario.

**EJEMPLO PRÁCTICO**  
Ingresar datos válidos y completar una compra.

**TECHNICAL ENGLISH**  
A main successful flow without exceptional or error conditions.

**SIMPLE ENGLISH**  
The normal successful path through a process.

#### QA-075-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Cómo se llama este recorrido?

**ESCENARIO PRÁCTICO**  
Un usuario elige producto, paga con tarjeta válida y recibe confirmación sin interrupciones.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Happy Path  
**Traducción:** Flujo ideal

**CONCEPTO**  
Camino principal exitoso, sin errores ni excepciones, para alcanzar el objetivo del usuario.

**¿POR QUÉ ES CORRECTO?**  
Es el flujo normal exitoso completo.

**TECHNICAL ENGLISH**  
A main successful flow without exceptional or error conditions.

**SIMPLE ENGLISH**  
The normal successful path through a process.

---

### 076. Positive Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-076-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Positive Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Positive Testing  
**Traducción:** Pruebas positivas

**CONCEPTO**  
Pruebas que usan entradas y condiciones válidas para comprobar que el comportamiento permitido funciona.

**EJEMPLO PRÁCTICO**  
Crear una cuenta con un correo válido.

**TECHNICAL ENGLISH**  
Testing expected behavior using valid inputs and conditions.

**SIMPLE ENGLISH**  
Checking that valid actions and data work correctly.

#### QA-076-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
QA prueba varios formatos de número de teléfono permitidos para verificar su aceptación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Positive Testing  
**Traducción:** Pruebas positivas

**CONCEPTO**  
Pruebas que usan entradas y condiciones válidas para comprobar que el comportamiento permitido funciona.

**¿POR QUÉ ES CORRECTO?**  
Utiliza condiciones válidas; no necesariamente recorre un flujo completo.

**TECHNICAL ENGLISH**  
Testing expected behavior using valid inputs and conditions.

**SIMPLE ENGLISH**  
Checking that valid actions and data work correctly.

---

### 077. Negative Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-077-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Negative Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Negative Testing  
**Traducción:** Pruebas negativas

**CONCEPTO**  
Pruebas que usan entradas o acciones inválidas para evaluar su manejo correcto.

**EJEMPLO PRÁCTICO**  
Intentar registrarse con correo sin arroba.

**TECHNICAL ENGLISH**  
Testing how a system handles invalid inputs or disallowed conditions.

**SIMPLE ENGLISH**  
Checking how software handles invalid actions or data.

#### QA-077-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
QA introduce un descuento negativo para verificar que el servidor lo rechaza sin guardar datos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Negative Testing  
**Traducción:** Pruebas negativas

**CONCEPTO**  
Pruebas que usan entradas o acciones inválidas para evaluar su manejo correcto.

**¿POR QUÉ ES CORRECTO?**  
Provoca una condición inválida para comprobar manejo seguro y correcto.

**TECHNICAL ENGLISH**  
Testing how a system handles invalid inputs or disallowed conditions.

**SIMPLE ENGLISH**  
Checking how software handles invalid actions or data.

---

### 078. Statement Coverage

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Design and Coverage

#### QA-078-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Statement Coverage  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Statement Coverage  
**Traducción:** Cobertura de sentencias

**CONCEPTO**  
Porcentaje de sentencias ejecutables ejercitadas por las pruebas respecto al total definido.

**EJEMPLO PRÁCTICO**  
Ejecutar 8 de 10 sentencias: 80 % de cobertura.

**TECHNICAL ENGLISH**  
The proportion of executable statements exercised by tests.

**SIMPLE ENGLISH**  
How many executable statements the tests run.

#### QA-078-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué métrica calcula?

**ESCENARIO PRÁCTICO**  
Un informe cuenta cuántas instrucciones ejecutables de código se recorrieron al correr la suite.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Statement Coverage  
**Traducción:** Cobertura de sentencias

**CONCEPTO**  
Porcentaje de sentencias ejecutables ejercitadas por las pruebas respecto al total definido.

**¿POR QUÉ ES CORRECTO?**  
La unidad de cobertura es la sentencia, no la rama.

**TECHNICAL ENGLISH**  
The proportion of executable statements exercised by tests.

**SIMPLE ENGLISH**  
How many executable statements the tests run.

---

### 079. Branch Coverage

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Design and Coverage

#### QA-079-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Branch Coverage  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Branch Coverage  
**Traducción:** Cobertura de ramas

**CONCEPTO**  
Porcentaje de ramas del flujo de control ejercitadas por las pruebas.

**EJEMPLO PRÁCTICO**  
Ejercitar ambos resultados de un if.

**TECHNICAL ENGLISH**  
The proportion of control-flow branches exercised by tests.

**SIMPLE ENGLISH**  
How many possible control-flow branches tests run.

#### QA-079-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué cobertura obtiene?

**ESCENARIO PRÁCTICO**  
QA usa casos que recorren las alternativas verdadera y falsa de los condicionales y mide las ramas ejercitadas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Branch Coverage  
**Traducción:** Cobertura de ramas

**CONCEPTO**  
Porcentaje de ramas del flujo de control ejercitadas por las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Se cuentan ramas del flujo de control.

**TECHNICAL ENGLISH**  
The proportion of control-flow branches exercised by tests.

**SIMPLE ENGLISH**  
How many possible control-flow branches tests run.

---

### 080. Risk-based Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-080-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Risk-based Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Risk-based Testing  
**Traducción:** Pruebas basadas en riesgos

**CONCEPTO**  
Enfoque que selecciona, prioriza y ajusta las pruebas según el nivel de riesgo.

**EJEMPLO PRÁCTICO**  
Dar mayor esfuerzo a transferencias que a colores.

**TECHNICAL ENGLISH**  
Testing in which risks drive selection, priority, and testing effort.

**SIMPLE ENGLISH**  
Testing the riskiest areas first and more deeply.

#### QA-080-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
Con dos días disponibles, QA concentra pruebas en funciones con mayor probabilidad e impacto de fallo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Risk-based Testing  
**Traducción:** Pruebas basadas en riesgos

**CONCEPTO**  
Enfoque que selecciona, prioriza y ajusta las pruebas según el nivel de riesgo.

**¿POR QUÉ ES CORRECTO?**  
El riesgo determina prioridad y profundidad de prueba.

**TECHNICAL ENGLISH**  
Testing in which risks drive selection, priority, and testing effort.

**SIMPLE ENGLISH**  
Testing the riskiest areas first and more deeply.

---

### 081. Test Oracle

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-081-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Test Oracle  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Oracle  
**Traducción:** Oráculo de prueba

**CONCEPTO**  
Fuente o mecanismo utilizado para determinar el resultado que debería obtenerse.

**EJEMPLO PRÁCTICO**  
Usar una tabla oficial de tarifas para verificar un cálculo.

**TECHNICAL ENGLISH**  
A source or mechanism used to determine expected test outcomes.

**SIMPLE ENGLISH**  
A source that tells us what the correct result should be.

#### QA-081-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué papel cumple esa referencia?

**ESCENARIO PRÁCTICO**  
QA compara el impuesto calculado por la aplicación con una fórmula legal independiente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Oracle  
**Traducción:** Oráculo de prueba

**CONCEPTO**  
Fuente o mecanismo utilizado para determinar el resultado que debería obtenerse.

**¿POR QUÉ ES CORRECTO?**  
Permite determinar qué resultado es correcto.

**TECHNICAL ENGLISH**  
A source or mechanism used to determine expected test outcomes.

**SIMPLE ENGLISH**  
A source that tells us what the correct result should be.

---

### 082. Traceability Matrix

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-082-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Traceability Matrix  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Traceability Matrix  
**Traducción:** Matriz de trazabilidad

**CONCEPTO**  
Artefacto que representa relaciones entre requisitos, casos y otros elementos para visualizar cobertura o impacto.

**EJEMPLO PRÁCTICO**  
Tabla con requisitos en filas y casos asociados.

**TECHNICAL ENGLISH**  
A structured mapping of relationships between requirements, tests, or other work products.

**SIMPLE ENGLISH**  
A table linking requirements to tests and related items.

#### QA-082-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué artefacto creó?

**ESCENARIO PRÁCTICO**  
QA crea una hoja que relaciona cada requisito con sus casos y marca los que no tienen pruebas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Traceability Matrix  
**Traducción:** Matriz de trazabilidad

**CONCEPTO**  
Artefacto que representa relaciones entre requisitos, casos y otros elementos para visualizar cobertura o impacto.

**¿POR QUÉ ES CORRECTO?**  
Es la representación estructurada de vínculos de trazabilidad.

**TECHNICAL ENGLISH**  
A structured mapping of relationships between requirements, tests, or other work products.

**SIMPLE ENGLISH**  
A table linking requirements to tests and related items.

---

### 083. Defect Clustering

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-083-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Defect Clustering  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Defect Clustering  
**Traducción:** Concentración de defectos

**CONCEPTO**  
Principio según el cual una parte pequeña de los componentes suele concentrar gran parte de los defectos.

**EJEMPLO PRÁCTICO**  
La mayoría de defectos aparece en facturación.

**TECHNICAL ENGLISH**  
The tendency for defects to be concentrated in a relatively small set of components.

**SIMPLE ENGLISH**  
Many defects tend to occur in a few areas.

#### QA-083-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué principio ilustra?

**ESCENARIO PRÁCTICO**  
En varias entregas, el 70 % de defectos se concentra en dos de diez módulos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Defect Clustering  
**Traducción:** Concentración de defectos

**CONCEPTO**  
Principio según el cual una parte pequeña de los componentes suele concentrar gran parte de los defectos.

**¿POR QUÉ ES CORRECTO?**  
Los defectos no se distribuyen necesariamente de manera uniforme.

**TECHNICAL ENGLISH**  
The tendency for defects to be concentrated in a relatively small set of components.

**SIMPLE ENGLISH**  
Many defects tend to occur in a few areas.

---

### 084. Test Charter

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Test Design and Coverage

#### QA-084-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Test Charter  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Charter  
**Traducción:** Carta de pruebas

**CONCEPTO**  
Descripción de la misión, alcance y orientación de una sesión de pruebas exploratorias.

**EJEMPLO PRÁCTICO**  
Explorar recuperación de cuenta y riesgos de sesión.

**TECHNICAL ENGLISH**  
A statement of the mission and scope guiding an exploratory testing session.

**SIMPLE ENGLISH**  
A short mission that guides an exploratory test session.

#### QA-084-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué artefacto es?

**ESCENARIO PRÁCTICO**  
Antes de explorar, QA escribe «investigar pérdida de carrito al cambiar de dispositivo» y delimita el alcance.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Charter  
**Traducción:** Carta de pruebas

**CONCEPTO**  
Descripción de la misión, alcance y orientación de una sesión de pruebas exploratorias.

**¿POR QUÉ ES CORRECTO?**  
Define una misión sin prescribir pasos exactos.

**TECHNICAL ENGLISH**  
A statement of the mission and scope guiding an exploratory testing session.

**SIMPLE ENGLISH**  
A short mission that guides an exploratory test session.

---

### 085. Heuristics

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Design and Coverage

#### QA-085-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Heuristics  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Heuristics  
**Traducción:** Heurísticas

**CONCEPTO**  
Reglas prácticas que ayudan a decidir qué investigar o cómo probar, sin garantizar una solución completa.

**EJEMPLO PRÁCTICO**  
Probar datos vacíos, largos y duplicados como guía.

**TECHNICAL ENGLISH**  
Experience-informed rules of thumb that guide testing decisions.

**SIMPLE ENGLISH**  
Practical rules that help testers decide what to try.

#### QA-085-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Cómo se llaman?

**ESCENARIO PRÁCTICO**  
QA utiliza reglas prácticas para recordar situaciones comunes, sabiendo que no cubren todos los riesgos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Heuristics  
**Traducción:** Heurísticas

**CONCEPTO**  
Reglas prácticas que ayudan a decidir qué investigar o cómo probar, sin garantizar una solución completa.

**¿POR QUÉ ES CORRECTO?**  
Orientan decisiones sin garantizar exhaustividad.

**TECHNICAL ENGLISH**  
Experience-informed rules of thumb that guide testing decisions.

**SIMPLE ENGLISH**  
Practical rules that help testers decide what to try.

---

### 086. Time-boxing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Design and Coverage

#### QA-086-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Time-boxing  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Time-boxing  
**Traducción:** Limitación de tiempo

**CONCEPTO**  
Asignación de un intervalo fijo para realizar una actividad y revisar su resultado al finalizar.

**EJEMPLO PRÁCTICO**  
Dedicar 45 minutos a explorar búsquedas.

**TECHNICAL ENGLISH**  
Allocating a fixed period for an activity.

**SIMPLE ENGLISH**  
Setting a fixed amount of time for a task.

#### QA-086-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué práctica aplica?

**ESCENARIO PRÁCTICO**  
QA decide que la investigación durará exactamente 30 minutos y luego revisará hallazgos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Time-boxing  
**Traducción:** Limitación de tiempo

**CONCEPTO**  
Asignación de un intervalo fijo para realizar una actividad y revisar su resultado al finalizar.

**¿POR QUÉ ES CORRECTO?**  
Se limita la duración de la actividad, independientemente del alcance.

**TECHNICAL ENGLISH**  
Allocating a fixed period for an activity.

**SIMPLE ENGLISH**  
Setting a fixed amount of time for a task.

---

### 087. Session-based Testing

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Design and Coverage

#### QA-087-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Título:** Session-based Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Session-based Testing  
**Traducción:** Pruebas basadas en sesiones

**CONCEPTO**  
Enfoque que organiza pruebas, generalmente exploratorias, en sesiones con misión, tiempo, registro y revisión.

**EJEMPLO PRÁCTICO**  
Explorar pagos durante 60 minutos y revisar hallazgos.

**TECHNICAL ENGLISH**  
A structured approach organizing testing into chartered, time-limited, documented sessions.

**SIMPLE ENGLISH**  
Exploring software in planned sessions with notes and review.

#### QA-087-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Design and Coverage  
**Categoría:** TEST TECHNIQUE / CONCEPT  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
El equipo asigna una misión, ejecuta durante 45 minutos, registra cobertura y defectos y realiza un cierre.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Session-based Testing  
**Traducción:** Pruebas basadas en sesiones

**CONCEPTO**  
Enfoque que organiza pruebas, generalmente exploratorias, en sesiones con misión, tiempo, registro y revisión.

**¿POR QUÉ ES CORRECTO?**  
Combina misión, tiempo, documentación y revisión de la sesión.

**TECHNICAL ENGLISH**  
A structured approach organizing testing into chartered, time-limited, documented sessions.

**SIMPLE ENGLISH**  
Exploring software in planned sessions with notes and review.

---


## Agile y procesos

**Consulta técnica del módulo:** [Scrum Guide 2020](https://scrumguides.org/scrum-guide.html) · [ISTQB CTFL](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/)

### 088. Agile Testing

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-088-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Agile Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Agile Testing  
**Traducción:** Pruebas ágiles

**CONCEPTO**  
Enfoque que integra las pruebas continuamente en el desarrollo iterativo, con colaboración y retroalimentación rápida.

**EJEMPLO PRÁCTICO**  
Diseñar y ejecutar pruebas dentro de cada iteración.

**TECHNICAL ENGLISH**  
Testing integrated throughout iterative development with collaboration and timely feedback.

**SIMPLE ENGLISH**  
Testing continuously as an agile team builds software.

#### QA-088-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué enfoque general usa?

**ESCENARIO PRÁCTICO**  
QA participa desde el refinamiento, prueba incrementos pequeños y comunica hallazgos continuamente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Agile Testing  
**Traducción:** Pruebas ágiles

**CONCEPTO**  
Enfoque que integra las pruebas continuamente en el desarrollo iterativo, con colaboración y retroalimentación rápida.

**¿POR QUÉ ES CORRECTO?**  
Las pruebas están integradas en el ciclo ágil y no reservadas para el final.

**TECHNICAL ENGLISH**  
Testing integrated throughout iterative development with collaboration and timely feedback.

**SIMPLE ENGLISH**  
Testing continuously as an agile team builds software.

---

### 089. Scrum

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-089-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Scrum  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Scrum  
**Traducción:** Scrum

**CONCEPTO**  
Marco ligero para desarrollar soluciones a problemas complejos mediante trabajo adaptativo, Sprints e inspección continua.

**EJEMPLO PRÁCTICO**  
Equipo con Product Owner, Scrum Master y Developers.

**TECHNICAL ENGLISH**  
A lightweight framework for adaptive work on complex problems.

**SIMPLE ENGLISH**  
A framework where a team delivers and improves work in Sprints.

#### QA-089-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué marco aplica?

**ESCENARIO PRÁCTICO**  
Un equipo organiza su trabajo en Sprints con objetivos, eventos de inspección y tres responsabilidades definidas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Scrum  
**Traducción:** Scrum

**CONCEPTO**  
Marco ligero para desarrollar soluciones a problemas complejos mediante trabajo adaptativo, Sprints e inspección continua.

**¿POR QUÉ ES CORRECTO?**  
Los Sprints y esas responsabilidades son elementos propios de Scrum.

**TECHNICAL ENGLISH**  
A lightweight framework for adaptive work on complex problems.

**SIMPLE ENGLISH**  
A framework where a team delivers and improves work in Sprints.

---

### 090. Kanban

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-090-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Kanban  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Kanban  
**Traducción:** Kanban

**CONCEPTO**  
Estrategia de gestión de flujo que visualiza trabajo, controla trabajo en curso y mejora su movimiento.

**EJEMPLO PRÁCTICO**  
Tablero con límite de tres tareas en testing.

**TECHNICAL ENGLISH**  
A strategy for optimizing flow through visualization and work-in-progress control.

**SIMPLE ENGLISH**  
Managing work by visualizing it and limiting work in progress.

#### QA-090-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
El equipo visualiza estados, establece límites de tareas activas y mejora el tiempo de entrega sin exigir Sprints.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Kanban  
**Traducción:** Kanban

**CONCEPTO**  
Estrategia de gestión de flujo que visualiza trabajo, controla trabajo en curso y mejora su movimiento.

**¿POR QUÉ ES CORRECTO?**  
Se gestiona el flujo y se limita el trabajo en curso.

**TECHNICAL ENGLISH**  
A strategy for optimizing flow through visualization and work-in-progress control.

**SIMPLE ENGLISH**  
Managing work by visualizing it and limiting work in progress.

---

### 091. Sprint

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-091-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Sprint  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Sprint  
**Traducción:** Sprint

**CONCEPTO**  
Evento de Scrum de duración fija de un mes o menos durante el cual se trabaja hacia un objetivo y se crea valor.

**EJEMPLO PRÁCTICO**  
Una iteración de dos semanas con objetivo definido.

**TECHNICAL ENGLISH**  
A fixed-length Scrum event of one month or less for creating value.

**SIMPLE ENGLISH**  
A fixed period in Scrum for working toward a goal.

#### QA-091-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Cómo se llama ese evento contenedor en Scrum?

**ESCENARIO PRÁCTICO**  
Durante diez días laborables, el equipo trabaja hacia un objetivo y adapta su plan diariamente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Sprint  
**Traducción:** Sprint

**CONCEPTO**  
Evento de Scrum de duración fija de un mes o menos durante el cual se trabaja hacia un objetivo y se crea valor.

**¿POR QUÉ ES CORRECTO?**  
Es el período que contiene el trabajo y los otros eventos de Scrum.

**TECHNICAL ENGLISH**  
A fixed-length Scrum event of one month or less for creating value.

**SIMPLE ENGLISH**  
A fixed period in Scrum for working toward a goal.

---

### 092. User Story

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-092-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** User Story  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** User Story  
**Traducción:** Historia de usuario

**CONCEPTO**  
Descripción breve de una necesidad desde la perspectiva de quien obtiene valor, usada para facilitar conversación.

**EJEMPLO PRÁCTICO**  
Como comprador, quiero guardar favoritos para encontrarlos después.

**TECHNICAL ENGLISH**  
A concise description of a user need intended to support conversation about value.

**SIMPLE ENGLISH**  
A short description of what a user needs and why.

#### QA-092-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué formato de requisito usa?

**ESCENARIO PRÁCTICO**  
El equipo escribe «Como cliente, quiero descargar facturas para llevar mi contabilidad».

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** User Story  
**Traducción:** Historia de usuario

**CONCEPTO**  
Descripción breve de una necesidad desde la perspectiva de quien obtiene valor, usada para facilitar conversación.

**¿POR QUÉ ES CORRECTO?**  
Expresa una necesidad y su valor desde una perspectiva de usuario.

**TECHNICAL ENGLISH**  
A concise description of a user need intended to support conversation about value.

**SIMPLE ENGLISH**  
A short description of what a user needs and why.

---

### 093. Epic

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-093-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Epic  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Epic  
**Traducción:** Épica

**CONCEPTO**  
Elemento de trabajo amplio que normalmente se divide en historias o tareas más pequeñas.

**EJEMPLO PRÁCTICO**  
Implementar toda la experiencia de pagos.

**TECHNICAL ENGLISH**  
A large work item typically decomposed into smaller work items.

**SIMPLE ENGLISH**  
A large piece of work that can be split into smaller stories.

#### QA-093-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Cómo denomina ese elemento amplio?

**ESCENARIO PRÁCTICO**  
La iniciativa de fidelización incluye puntos, beneficios y canjes; el equipo la divide en varias historias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Epic  
**Traducción:** Épica

**CONCEPTO**  
Elemento de trabajo amplio que normalmente se divide en historias o tareas más pequeñas.

**¿POR QUÉ ES CORRECTO?**  
Representa trabajo demasiado grande para manejarlo como una sola historia.

**TECHNICAL ENGLISH**  
A large work item typically decomposed into smaller work items.

**SIMPLE ENGLISH**  
A large piece of work that can be split into smaller stories.

---

### 094. Backlog

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-094-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Backlog  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Backlog  
**Traducción:** Lista de trabajo pendiente

**CONCEPTO**  
Colección de elementos de trabajo por abordar; en Scrum, el Product Backlog es una lista ordenada de mejoras del producto.

**EJEMPLO PRÁCTICO**  
Lista de mejoras, defectos y nuevas funciones.

**TECHNICAL ENGLISH**  
A collection of work items awaiting attention, ordered when appropriate.

**SIMPLE ENGLISH**  
A list of work that still needs to be done.

#### QA-094-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué artefacto es?

**ESCENARIO PRÁCTICO**  
El Product Owner mantiene una lista ordenada de mejoras, defectos y necesidades futuras.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Backlog  
**Traducción:** Lista de trabajo pendiente

**CONCEPTO**  
Colección de elementos de trabajo por abordar; en Scrum, el Product Backlog es una lista ordenada de mejoras del producto.

**¿POR QUÉ ES CORRECTO?**  
Es el Product Backlog; backlog es el nombre general.

**TECHNICAL ENGLISH**  
A collection of work items awaiting attention, ordered when appropriate.

**SIMPLE ENGLISH**  
A list of work that still needs to be done.

---

### 095. Backlog Refinement

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-095-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Backlog Refinement  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Backlog Refinement  
**Traducción:** Refinamiento del backlog

**CONCEPTO**  
Actividad continua de aclarar, descomponer y detallar elementos pendientes para hacerlos manejables.

**EJEMPLO PRÁCTICO**  
Dividir una historia de reportes en varias historias.

**TECHNICAL ENGLISH**  
Ongoing work to clarify, split, and add detail to backlog items.

**SIMPLE ENGLISH**  
Making upcoming work clearer and smaller.

#### QA-095-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué actividad realizan?

**ESCENARIO PRÁCTICO**  
QA, desarrollo y negocio aclaran criterios y dividen elementos grandes antes de seleccionarlos para un Sprint.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Backlog Refinement  
**Traducción:** Refinamiento del backlog

**CONCEPTO**  
Actividad continua de aclarar, descomponer y detallar elementos pendientes para hacerlos manejables.

**¿POR QUÉ ES CORRECTO?**  
Se preparan elementos del backlog; no es un evento formal obligatorio de Scrum.

**TECHNICAL ENGLISH**  
Ongoing work to clarify, split, and add detail to backlog items.

**SIMPLE ENGLISH**  
Making upcoming work clearer and smaller.

---

### 096. Daily Standup

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-096-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Daily Standup  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Daily Standup  
**Traducción:** Reunión diaria breve

**CONCEPTO**  
Reunión corta para coordinar el trabajo; en Scrum, el Daily Scrum inspecciona el avance hacia el Sprint Goal y adapta el plan.

**EJEMPLO PRÁCTICO**  
Ajustar el plan del día por una dependencia bloqueada.

**TECHNICAL ENGLISH**  
A short daily coordination meeting; the Daily Scrum adapts work toward the Sprint Goal.

**SIMPLE ENGLISH**  
A short daily meeting to coordinate progress and next steps.

#### QA-096-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué evento diario es?

**ESCENARIO PRÁCTICO**  
Los Developers se reúnen durante 15 minutos para revisar progreso hacia el objetivo y ajustar el plan.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Daily Standup  
**Traducción:** Reunión diaria breve

**CONCEPTO**  
Reunión corta para coordinar el trabajo; en Scrum, el Daily Scrum inspecciona el avance hacia el Sprint Goal y adapta el plan.

**¿POR QUÉ ES CORRECTO?**  
En Scrum se llama Daily Scrum; standup es un nombre común, no exige estar de pie.

**TECHNICAL ENGLISH**  
A short daily coordination meeting; the Daily Scrum adapts work toward the Sprint Goal.

**SIMPLE ENGLISH**  
A short daily meeting to coordinate progress and next steps.

---

### 097. Sprint Planning

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-097-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Sprint Planning  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Sprint Planning  
**Traducción:** Planificación del Sprint

**CONCEPTO**  
Evento de Scrum donde se define por qué el Sprint es valioso, qué se hará y cómo se abordará.

**EJEMPLO PRÁCTICO**  
Seleccionar historias y establecer un objetivo.

**TECHNICAL ENGLISH**  
The Scrum event that establishes the Sprint Goal, selected work, and delivery plan.

**SIMPLE ENGLISH**  
Planning why, what, and how the team will work in the Sprint.

#### QA-097-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué evento realiza?

**ESCENARIO PRÁCTICO**  
Al iniciar la iteración, el equipo define objetivo, selecciona trabajo y prepara un plan para entregarlo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Sprint Planning  
**Traducción:** Planificación del Sprint

**CONCEPTO**  
Evento de Scrum donde se define por qué el Sprint es valioso, qué se hará y cómo se abordará.

**¿POR QUÉ ES CORRECTO?**  
Establece el propósito y plan inicial del Sprint.

**TECHNICAL ENGLISH**  
The Scrum event that establishes the Sprint Goal, selected work, and delivery plan.

**SIMPLE ENGLISH**  
Planning why, what, and how the team will work in the Sprint.

---

### 098. Sprint Review

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-098-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Sprint Review  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Sprint Review  
**Traducción:** Revisión del Sprint

**CONCEPTO**  
Evento de Scrum para inspeccionar el resultado del Sprint con stakeholders y adaptar el trabajo futuro.

**EJEMPLO PRÁCTICO**  
Mostrar un incremento y ajustar prioridades con clientes.

**TECHNICAL ENGLISH**  
The Scrum event for inspecting the Sprint outcome and adapting future work with stakeholders.

**SIMPLE ENGLISH**  
Reviewing the Sprint outcome and discussing what to do next.

#### QA-098-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué evento es?

**ESCENARIO PRÁCTICO**  
El equipo y stakeholders evalúan el incremento y los cambios del entorno para decidir siguientes pasos del producto.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Sprint Review  
**Traducción:** Revisión del Sprint

**CONCEPTO**  
Evento de Scrum para inspeccionar el resultado del Sprint con stakeholders y adaptar el trabajo futuro.

**¿POR QUÉ ES CORRECTO?**  
Inspecciona el resultado y adapta el rumbo, no solo presenta una demo.

**TECHNICAL ENGLISH**  
The Scrum event for inspecting the Sprint outcome and adapting future work with stakeholders.

**SIMPLE ENGLISH**  
Reviewing the Sprint outcome and discussing what to do next.

---

### 099. Retrospective

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-099-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Retrospective  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Retrospective  
**Traducción:** Retrospectiva

**CONCEPTO**  
Evento de Scrum para inspeccionar cómo se trabajó y planificar mejoras en calidad y efectividad.

**EJEMPLO PRÁCTICO**  
Acordar revisar requisitos antes de programar.

**TECHNICAL ENGLISH**  
A Scrum event for inspecting teamwork and planning improvements in quality and effectiveness.

**SIMPLE ENGLISH**  
A meeting to improve how the team works.

#### QA-099-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué evento realiza?

**ESCENARIO PRÁCTICO**  
El equipo analiza por qué hubo muchos bloqueos y acuerda cambios de colaboración para el próximo Sprint.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Retrospective  
**Traducción:** Retrospectiva

**CONCEPTO**  
Evento de Scrum para inspeccionar cómo se trabajó y planificar mejoras en calidad y efectividad.

**¿POR QUÉ ES CORRECTO?**  
Se enfoca en mejorar el proceso de trabajo, no en revisar el producto con clientes.

**TECHNICAL ENGLISH**  
A Scrum event for inspecting teamwork and planning improvements in quality and effectiveness.

**SIMPLE ENGLISH**  
A meeting to improve how the team works.

---

### 100. Definition Of Done

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-100-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Definition Of Done  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Definition Of Done  
**Traducción:** Definición de terminado

**CONCEPTO**  
Descripción compartida de las condiciones de calidad que debe cumplir un incremento para considerarse terminado.

**EJEMPLO PRÁCTICO**  
Código revisado y pruebas requeridas superadas.

**TECHNICAL ENGLISH**  
A shared description of the quality conditions an Increment must satisfy to be considered done.

**SIMPLE ENGLISH**  
The shared quality rules for finished work.

#### QA-100-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué compromiso se aplica?

**ESCENARIO PRÁCTICO**  
Todas las historias deben satisfacer estándares comunes de revisión, pruebas y seguridad para integrarse al incremento.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Definition Of Done  
**Traducción:** Definición de terminado

**CONCEPTO**  
Descripción compartida de las condiciones de calidad que debe cumplir un incremento para considerarse terminado.

**¿POR QUÉ ES CORRECTO?**  
Es un estándar de calidad común del incremento, no criterios de una historia particular.

**TECHNICAL ENGLISH**  
A shared description of the quality conditions an Increment must satisfy to be considered done.

**SIMPLE ENGLISH**  
The shared quality rules for finished work.

---

### 101. Definition Of Ready

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-101-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Definition Of Ready  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Definition Of Ready  
**Traducción:** Definición de preparado

**CONCEPTO**  
Acuerdo opcional de un equipo sobre condiciones para considerar un elemento suficientemente claro para comenzar.

**EJEMPLO PRÁCTICO**  
Historia entendida, dependencias claras y criterios definidos.

**TECHNICAL ENGLISH**  
An optional team agreement on when a work item is sufficiently prepared to start.

**SIMPLE ENGLISH**  
Shared rules for when work is ready to begin.

#### QA-101-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué práctica opcional es?

**ESCENARIO PRÁCTICO**  
Antes de seleccionar una historia, el equipo aplica una lista acordada de claridad y dependencias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Definition Of Ready  
**Traducción:** Definición de preparado

**CONCEPTO**  
Acuerdo opcional de un equipo sobre condiciones para considerar un elemento suficientemente claro para comenzar.

**¿POR QUÉ ES CORRECTO?**  
Define preparación previa al trabajo; no es un compromiso oficial de Scrum.

**TECHNICAL ENGLISH**  
An optional team agreement on when a work item is sufficiently prepared to start.

**SIMPLE ENGLISH**  
Shared rules for when work is ready to begin.

---

### 102. Story Points

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Agile and Processes

#### QA-102-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Story Points  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Story Points  
**Traducción:** Puntos de historia

**CONCEPTO**  
Unidad relativa que algunos equipos usan para estimar tamaño, complejidad e incertidumbre del trabajo.

**EJEMPLO PRÁCTICO**  
Estimar una historia con 5 puntos y otra con 2.

**TECHNICAL ENGLISH**  
A relative unit for estimating work size, complexity, and uncertainty.

**SIMPLE ENGLISH**  
A relative way to estimate how big a task is.

#### QA-102-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué unidad usa?

**ESCENARIO PRÁCTICO**  
El equipo compara historias usando valores 1, 2, 3, 5 y 8 sin convertirlos directamente en horas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Story Points  
**Traducción:** Puntos de historia

**CONCEPTO**  
Unidad relativa que algunos equipos usan para estimar tamaño, complejidad e incertidumbre del trabajo.

**¿POR QUÉ ES CORRECTO?**  
Es estimación relativa, no una duración fija ni requisito de Scrum.

**TECHNICAL ENGLISH**  
A relative unit for estimating work size, complexity, and uncertainty.

**SIMPLE ENGLISH**  
A relative way to estimate how big a task is.

---

### 103. Quality Gate

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-103-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Quality Gate  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Quality Gate  
**Traducción:** Puerta de calidad

**CONCEPTO**  
Conjunto de condiciones que deben cumplirse para permitir que un producto o cambio avance a otra etapa.

**EJEMPLO PRÁCTICO**  
Bloquear integración si fallan pruebas críticas.

**TECHNICAL ENGLISH**  
A set of quality conditions controlling whether work may proceed.

**SIMPLE ENGLISH**  
Quality checks that must pass before work moves forward.

#### QA-103-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué mecanismo aplica?

**ESCENARIO PRÁCTICO**  
El pipeline impide desplegar si las pruebas fallan o el análisis detecta problemas por encima del límite aceptado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Quality Gate  
**Traducción:** Puerta de calidad

**CONCEPTO**  
Conjunto de condiciones que deben cumplirse para permitir que un producto o cambio avance a otra etapa.

**¿POR QUÉ ES CORRECTO?**  
El avance está condicionado a criterios de calidad.

**TECHNICAL ENGLISH**  
A set of quality conditions controlling whether work may proceed.

**SIMPLE ENGLISH**  
Quality checks that must pass before work moves forward.

---

### 104. Shift-left

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-104-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Shift-left  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Shift-left  
**Traducción:** Desplazamiento a la izquierda

**CONCEPTO**  
Enfoque que adelanta actividades de calidad y prueba en el ciclo de desarrollo.

**EJEMPLO PRÁCTICO**  
Revisar criterios de aceptación antes de codificar.

**TECHNICAL ENGLISH**  
An approach that moves testing and quality activities earlier in development.

**SIMPLE ENGLISH**  
Testing and preventing problems earlier.

#### QA-104-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
QA analiza requisitos y diseña casos antes de que exista una versión ejecutable para detectar problemas temprano.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Shift-left  
**Traducción:** Desplazamiento a la izquierda

**CONCEPTO**  
Enfoque que adelanta actividades de calidad y prueba en el ciclo de desarrollo.

**¿POR QUÉ ES CORRECTO?**  
Desplaza actividades de calidad hacia etapas tempranas.

**TECHNICAL ENGLISH**  
An approach that moves testing and quality activities earlier in development.

**SIMPLE ENGLISH**  
Testing and preventing problems earlier.

---

### 105. Shift-right

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Agile and Processes

#### QA-105-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Shift-right  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Shift-right  
**Traducción:** Desplazamiento a la derecha

**CONCEPTO**  
Enfoque que obtiene evidencias de calidad en etapas posteriores, incluida operación, mediante prácticas controladas.

**EJEMPLO PRÁCTICO**  
Observar errores de una versión canaria.

**TECHNICAL ENGLISH**  
An approach that gathers quality evidence later in the lifecycle, including operation.

**SIMPLE ENGLISH**  
Learning about quality from software running after release.

#### QA-105-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
El equipo analiza métricas reales y realiza comprobaciones autorizadas tras desplegar para detectar problemas no visibles antes.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Shift-right  
**Traducción:** Desplazamiento a la derecha

**CONCEPTO**  
Enfoque que obtiene evidencias de calidad en etapas posteriores, incluida operación, mediante prácticas controladas.

**¿POR QUÉ ES CORRECTO?**  
Obtiene evidencia de comportamiento en operación, sin reemplazar pruebas previas.

**TECHNICAL ENGLISH**  
An approach that gathers quality evidence later in the lifecycle, including operation.

**SIMPLE ENGLISH**  
Learning about quality from software running after release.

---

### 106. Triage

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-106-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Triage  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Triage  
**Traducción:** Clasificación y evaluación de defectos

**CONCEPTO**  
Actividad de revisar problemas, determinar su validez, impacto, urgencia y tratamiento.

**EJEMPLO PRÁCTICO**  
Evaluar si un reporte es duplicado o requiere arreglo.

**TECHNICAL ENGLISH**  
The process of reviewing issues and deciding their classification and disposition.

**SIMPLE ENGLISH**  
Reviewing issues to decide what they are and how to handle them.

#### QA-106-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué actividad realizan?

**ESCENARIO PRÁCTICO**  
QA, desarrollo y producto revisan tickets nuevos, confirman cuáles son válidos y deciden responsables y urgencia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Triage  
**Traducción:** Clasificación y evaluación de defectos

**CONCEPTO**  
Actividad de revisar problemas, determinar su validez, impacto, urgencia y tratamiento.

**¿POR QUÉ ES CORRECTO?**  
Clasifican problemas y deciden su tratamiento.

**TECHNICAL ENGLISH**  
The process of reviewing issues and deciding their classification and disposition.

**SIMPLE ENGLISH**  
Reviewing issues to decide what they are and how to handle them.

---

### 107. Defect Lifecycle

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-107-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Defect Lifecycle  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Defect Lifecycle  
**Traducción:** Ciclo de vida del defecto

**CONCEPTO**  
Conjunto de estados y transiciones que sigue un defecto desde su identificación hasta su resolución o cierre.

**EJEMPLO PRÁCTICO**  
Abierto, en progreso, resuelto, confirmado y cerrado.

**TECHNICAL ENGLISH**  
The states and transitions a defect follows from discovery to disposition or closure.

**SIMPLE ENGLISH**  
The stages a reported defect goes through.

#### QA-107-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué proceso representa?

**ESCENARIO PRÁCTICO**  
Un ticket pasa de nuevo a asignado, luego corregido y finalmente cerrado después de verificarlo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Defect Lifecycle  
**Traducción:** Ciclo de vida del defecto

**CONCEPTO**  
Conjunto de estados y transiciones que sigue un defecto desde su identificación hasta su resolución o cierre.

**¿POR QUÉ ES CORRECTO?**  
Describe la evolución del estado del defecto.

**TECHNICAL ENGLISH**  
The states and transitions a defect follows from discovery to disposition or closure.

**SIMPLE ENGLISH**  
The stages a reported defect goes through.

---

### 108. Defect Density

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Agile and Processes

#### QA-108-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Defect Density  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Defect Density  
**Traducción:** Densidad de defectos

**CONCEPTO**  
Número de defectos respecto a una unidad de tamaño definida del producto.

**EJEMPLO PRÁCTICO**  
10 defectos por 1.000 líneas de código.

**TECHNICAL ENGLISH**  
The number of defects relative to a defined measure of product size.

**SIMPLE ENGLISH**  
How many defects exist per unit of software size.

#### QA-108-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué métrica usa?

**ESCENARIO PRÁCTICO**  
QA compara módulos calculando defectos por mil líneas de código para ajustar por tamaño.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Defect Density  
**Traducción:** Densidad de defectos

**CONCEPTO**  
Número de defectos respecto a una unidad de tamaño definida del producto.

**¿POR QUÉ ES CORRECTO?**  
Normaliza el número de defectos por tamaño; no mide por sí sola calidad total.

**TECHNICAL ENGLISH**  
The number of defects relative to a defined measure of product size.

**SIMPLE ENGLISH**  
How many defects exist per unit of software size.

---

### 109. Pass Rate

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-109-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Pass Rate  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Pass Rate  
**Traducción:** Tasa de aprobación

**CONCEPTO**  
Proporción de pruebas aprobadas respecto a un conjunto definido, normalmente las ejecutadas.

**EJEMPLO PRÁCTICO**  
90 aprobadas de 100 ejecutadas: 90 %.

**TECHNICAL ENGLISH**  
The proportion of tests that pass within a defined denominator.

**SIMPLE ENGLISH**  
The percentage of tests that pass.

#### QA-109-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué métrica expresa el 90 %?

**ESCENARIO PRÁCTICO**  
De 80 pruebas ejecutadas con resultado final, 72 pasan y 8 fallan.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Pass Rate  
**Traducción:** Tasa de aprobación

**CONCEPTO**  
Proporción de pruebas aprobadas respecto a un conjunto definido, normalmente las ejecutadas.

**¿POR QUÉ ES CORRECTO?**  
Divide aprobadas entre ejecutadas según el denominador definido.

**TECHNICAL ENGLISH**  
The proportion of tests that pass within a defined denominator.

**SIMPLE ENGLISH**  
The percentage of tests that pass.

---

### 110. Test Cycle

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-110-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Test Cycle  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Cycle  
**Traducción:** Ciclo de pruebas

**CONCEPTO**  
Ronda planificada de actividades de prueba con alcance y período definidos; su significado varía por herramienta.

**EJEMPLO PRÁCTICO**  
Ronda de regresión de una versión durante tres días.

**TECHNICAL ENGLISH**  
A planned round of testing with a defined scope and period.

**SIMPLE ENGLISH**  
A planned round of testing work.

#### QA-110-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué agrupación temporal usa?

**ESCENARIO PRÁCTICO**  
QA organiza todas las ejecuciones de una entrega en una ronda de lunes a miércoles.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Cycle  
**Traducción:** Ciclo de pruebas

**CONCEPTO**  
Ronda planificada de actividades de prueba con alcance y período definidos; su significado varía por herramienta.

**¿POR QUÉ ES CORRECTO?**  
Agrupa trabajo de prueba de una ronda; no es necesariamente una única ejecución.

**TECHNICAL ENGLISH**  
A planned round of testing with a defined scope and period.

**SIMPLE ENGLISH**  
A planned round of testing work.

---

### 111. Test Run

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-111-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Test Run  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Run  
**Traducción:** Ejecución de pruebas

**CONCEPTO**  
Instancia concreta de ejecución de uno o varios casos, con resultados y contexto asociados.

**EJEMPLO PRÁCTICO**  
Ejecutar la suite de login en Chrome hoy.

**TECHNICAL ENGLISH**  
A specific execution instance of one or more test cases and its recorded results.

**SIMPLE ENGLISH**  
One recorded execution of a test or group of tests.

#### QA-111-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Cómo se llama cada instancia?

**ESCENARIO PRÁCTICO**  
Se ejecuta la misma suite en dos navegadores y se guardan resultados separados para cada ejecución.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Run  
**Traducción:** Ejecución de pruebas

**CONCEPTO**  
Instancia concreta de ejecución de uno o varios casos, con resultados y contexto asociados.

**¿POR QUÉ ES CORRECTO?**  
Cada instancia tiene resultados y contexto propios.

**TECHNICAL ENGLISH**  
A specific execution instance of one or more test cases and its recorded results.

**SIMPLE ENGLISH**  
One recorded execution of a test or group of tests.

---

### 112. Test Case Management

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-112-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Test Case Management  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Case Management  
**Traducción:** Gestión de casos de prueba

**CONCEPTO**  
Organización, mantenimiento, versionado y seguimiento de casos, conjuntos y resultados de prueba.

**EJEMPLO PRÁCTICO**  
Mantener casos actualizados en una herramienta central.

**TECHNICAL ENGLISH**  
Organizing, maintaining, and tracking test cases and their related execution records.

**SIMPLE ENGLISH**  
Keeping test cases and results organized and up to date.

#### QA-112-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
QA controla versiones de casos, elimina obsoletos, agrupa suites y revisa resultados en una plataforma.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Case Management  
**Traducción:** Gestión de casos de prueba

**CONCEPTO**  
Organización, mantenimiento, versionado y seguimiento de casos, conjuntos y resultados de prueba.

**¿POR QUÉ ES CORRECTO?**  
Administra el ciclo de vida de los casos y su información.

**TECHNICAL ENGLISH**  
Organizing, maintaining, and tracking test cases and their related execution records.

**SIMPLE ENGLISH**  
Keeping test cases and results organized and up to date.

---

### 113. Bug Bash

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-113-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Bug Bash  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Bug Bash  
**Traducción:** Jornada colaborativa de detección

**CONCEPTO**  
Sesión colectiva y limitada donde participantes prueban un producto para encontrar problemas y compartir hallazgos.

**EJEMPLO PRÁCTICO**  
Una hora de exploración con QA y desarrollo.

**TECHNICAL ENGLISH**  
A collaborative, time-limited testing event focused on finding issues.

**SIMPLE ENGLISH**  
A group session to find software problems together.

#### QA-113-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué actividad informal es?

**ESCENARIO PRÁCTICO**  
Antes del lanzamiento, varios equipos se reúnen para explorar el producto y registrar defectos en paralelo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Bug Bash  
**Traducción:** Jornada colaborativa de detección

**CONCEPTO**  
Sesión colectiva y limitada donde participantes prueban un producto para encontrar problemas y compartir hallazgos.

**¿POR QUÉ ES CORRECTO?**  
Es una jornada colaborativa enfocada en descubrir problemas.

**TECHNICAL ENGLISH**  
A collaborative, time-limited testing event focused on finding issues.

**SIMPLE ENGLISH**  
A group session to find software problems together.

---

### 114. Release Candidate

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Agile and Processes

#### QA-114-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Release Candidate  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Release Candidate  
**Traducción:** Versión candidata a lanzamiento

**CONCEPTO**  
Versión considerada potencialmente apta para publicar si supera las comprobaciones y criterios necesarios.

**EJEMPLO PRÁCTICO**  
1.4.0-rc.1 pendiente de aceptación.

**TECHNICAL ENGLISH**  
A software version considered a candidate for release if required checks succeed.

**SIMPLE ENGLISH**  
A version that may become the final release.

#### QA-114-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué tipo de versión es?

**ESCENARIO PRÁCTICO**  
El equipo congela una versión y solo la publicará si supera regresión y criterios de salida.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Release Candidate  
**Traducción:** Versión candidata a lanzamiento

**CONCEPTO**  
Versión considerada potencialmente apta para publicar si supera las comprobaciones y criterios necesarios.

**¿POR QUÉ ES CORRECTO?**  
Es candidata, todavía no necesariamente publicada ni aprobada.

**TECHNICAL ENGLISH**  
A software version considered a candidate for release if required checks succeed.

**SIMPLE ENGLISH**  
A version that may become the final release.

---

### 115. Risk Assessment

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Agile and Processes

#### QA-115-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Título:** Risk Assessment  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Risk Assessment  
**Traducción:** Evaluación de riesgos

**CONCEPTO**  
Actividad de identificar y analizar riesgos y valorar su nivel para decidir cómo abordarlos.

**EJEMPLO PRÁCTICO**  
Estimar probabilidad e impacto de pérdida de datos.

**TECHNICAL ENGLISH**  
Identifying, analyzing, and evaluating risks to support decisions.

**SIMPLE ENGLISH**  
Finding risks and judging how serious they are.

#### QA-115-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Agile and Processes  
**Categoría:** PROCESS / AGILE CONCEPT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Antes de planificar, el equipo identifica posibles fallos, estima su probabilidad e impacto y valora cuáles requieren atención.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Risk Assessment  
**Traducción:** Evaluación de riesgos

**CONCEPTO**  
Actividad de identificar y analizar riesgos y valorar su nivel para decidir cómo abordarlos.

**¿POR QUÉ ES CORRECTO?**  
Evalúa riesgos; la ejecución de pruebas basada en esos riesgos es otra actividad.

**TECHNICAL ENGLISH**  
Identifying, analyzing, and evaluating risks to support decisions.

**SIMPLE ENGLISH**  
Finding risks and judging how serious they are.

---


## Automatización

**Consulta técnica del módulo:** [ISTQB Glossary](https://glossary.istqb.org/) · documentación de las herramientas (ver referencias al final).

### 116. Test Automation

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-116-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Test Automation  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Automation  
**Traducción:** Automatización de pruebas

**CONCEPTO**  
Uso de software para ejecutar o apoyar actividades de prueba y evaluar resultados con menor intervención manual.

**EJEMPLO PRÁCTICO**  
Ejecutar pruebas de API cada noche.

**TECHNICAL ENGLISH**  
The use of software to perform or support testing activities automatically.

**SIMPLE ENGLISH**  
Using software to perform testing tasks automatically.

#### QA-116-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué práctica aplica?

**ESCENARIO PRÁCTICO**  
Un programa prepara datos, ejecuta comprobaciones y registra resultados sin que QA repita cada paso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Automation  
**Traducción:** Automatización de pruebas

**CONCEPTO**  
Uso de software para ejecutar o apoyar actividades de prueba y evaluar resultados con menor intervención manual.

**¿POR QUÉ ES CORRECTO?**  
Software realiza actividades de prueba de manera automática.

**TECHNICAL ENGLISH**  
The use of software to perform or support testing activities automatically.

**SIMPLE ENGLISH**  
Using software to perform testing tasks automatically.

---

### 117. Automation Framework

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-117-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Automation Framework  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Automation Framework  
**Traducción:** Framework de automatización

**CONCEPTO**  
Estructura reutilizable de componentes, convenciones y servicios que facilita crear y mantener pruebas automatizadas.

**EJEMPLO PRÁCTICO**  
Proyecto con configuración, helpers y reportes compartidos.

**TECHNICAL ENGLISH**  
A reusable structure of libraries, conventions, and utilities supporting automated testing.

**SIMPLE ENGLISH**  
A reusable structure that helps teams build and maintain automated tests.

#### QA-117-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué construye?

**ESCENARIO PRÁCTICO**  
QA crea una base común con gestión de datos, ejecución, informes y convenciones para todas las suites.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Automation Framework  
**Traducción:** Framework de automatización

**CONCEPTO**  
Estructura reutilizable de componentes, convenciones y servicios que facilita crear y mantener pruebas automatizadas.

**¿POR QUÉ ES CORRECTO?**  
Proporciona infraestructura reutilizable, no un solo script.

**TECHNICAL ENGLISH**  
A reusable structure of libraries, conventions, and utilities supporting automated testing.

**SIMPLE ENGLISH**  
A reusable structure that helps teams build and maintain automated tests.

---

### 118. Selenium

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-118-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Selenium  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Selenium  
**Traducción:** Selenium

**CONCEPTO**  
Conjunto de herramientas para automatizar navegadores web, especialmente mediante WebDriver.

**EJEMPLO PRÁCTICO**  
Abrir Firefox mediante Selenium WebDriver.

**TECHNICAL ENGLISH**  
A suite of tools for web browser automation, including WebDriver.

**SIMPLE ENGLISH**  
Tools for controlling web browsers in automated tests.

#### QA-118-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué conjunto de herramientas es?

**ESCENARIO PRÁCTICO**  
El proyecto de automatización web incluye WebDriver, IDE y Grid para controlar navegadores y distribuir ejecuciones.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Selenium  
**Traducción:** Selenium

**CONCEPTO**  
Conjunto de herramientas para automatizar navegadores web, especialmente mediante WebDriver.

**¿POR QUÉ ES CORRECTO?**  
WebDriver, IDE y Grid son los componentes característicos de este proyecto.

**TECHNICAL ENGLISH**  
A suite of tools for web browser automation, including WebDriver.

**SIMPLE ENGLISH**  
Tools for controlling web browsers in automated tests.

---

### 119. Cypress

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-119-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Cypress  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Cypress  
**Traducción:** Cypress

**CONCEPTO**  
Herramienta de pruebas web basada en JavaScript/TypeScript, con ejecución y depuración integradas.

**EJEMPLO PRÁCTICO**  
Usar cy.get() y cy.intercept() en una prueba.

**TECHNICAL ENGLISH**  
A JavaScript-based tool for web end-to-end and component testing.

**SIMPLE ENGLISH**  
A tool for testing web applications with JavaScript.

#### QA-119-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué herramienta usa?

**ESCENARIO PRÁCTICO**  
El código contiene cy.visit(), cy.get() y cy.intercept(), y el runner muestra cada comando.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Cypress  
**Traducción:** Cypress

**CONCEPTO**  
Herramienta de pruebas web basada en JavaScript/TypeScript, con ejecución y depuración integradas.

**¿POR QUÉ ES CORRECTO?**  
La API cy y su runner son características de Cypress.

**TECHNICAL ENGLISH**  
A JavaScript-based tool for web end-to-end and component testing.

**SIMPLE ENGLISH**  
A tool for testing web applications with JavaScript.

---

### 120. Playwright

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-120-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Playwright  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Playwright  
**Traducción:** Playwright

**CONCEPTO**  
Biblioteca y herramienta de automatización web que controla Chromium, Firefox y WebKit, con runner propio en JS/TS.

**EJEMPLO PRÁCTICO**  
Usar page.getByRole() para pulsar un botón.

**TECHNICAL ENGLISH**  
A browser automation library and testing toolkit supporting Chromium, Firefox, and WebKit.

**SIMPLE ENGLISH**  
A tool for automating tests in several browser engines.

#### QA-120-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué herramienta es?

**ESCENARIO PRÁCTICO**  
Una biblioteca de Microsoft automatiza Chromium, Firefox y WebKit, crea contextos aislados y ofrece getByRole() y Trace Viewer.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Playwright  
**Traducción:** Playwright

**CONCEPTO**  
Biblioteca y herramienta de automatización web que controla Chromium, Firefox y WebKit, con runner propio en JS/TS.

**¿POR QUÉ ES CORRECTO?**  
La combinación de motores, contextos y Trace Viewer caracteriza Playwright.

**TECHNICAL ENGLISH**  
A browser automation library and testing toolkit supporting Chromium, Firefox, and WebKit.

**SIMPLE ENGLISH**  
A tool for automating tests in several browser engines.

---

### 121. Appium

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-121-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Appium  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Appium  
**Traducción:** Appium

**CONCEPTO**  
Plataforma de automatización basada en drivers para interfaces de aplicaciones, especialmente móviles.

**EJEMPLO PRÁCTICO**  
Automatizar una app Android con UiAutomator2.

**TECHNICAL ENGLISH**  
A driver-based automation platform commonly used for mobile application interfaces.

**SIMPLE ENGLISH**  
A tool for automating mobile app interfaces.

#### QA-121-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué plataforma usa?

**ESCENARIO PRÁCTICO**  
QA ejecuta un servidor de automatización y utiliza el driver XCUITest para controlar una app iOS mediante sesiones WebDriver.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Appium  
**Traducción:** Appium

**CONCEPTO**  
Plataforma de automatización basada en drivers para interfaces de aplicaciones, especialmente móviles.

**¿POR QUÉ ES CORRECTO?**  
XCUITest como driver de esta arquitectura identifica Appium.

**TECHNICAL ENGLISH**  
A driver-based automation platform commonly used for mobile application interfaces.

**SIMPLE ENGLISH**  
A tool for automating mobile app interfaces.

---

### 122. JUnit

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-122-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** JUnit  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** JUnit  
**Traducción:** JUnit

**CONCEPTO**  
Framework de pruebas para Java y la JVM, utilizado para definir, organizar y ejecutar pruebas.

**EJEMPLO PRÁCTICO**  
Usar @Test y assertEquals de JUnit Jupiter.

**TECHNICAL ENGLISH**  
A testing framework for Java and JVM applications.

**SIMPLE ENGLISH**  
A framework for writing and running tests in Java.

#### QA-122-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué framework utiliza?

**ESCENARIO PRÁCTICO**  
Un proyecto Java usa el motor Jupiter, la anotación @Test y el lanzador de una plataforma de pruebas para la JVM.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** JUnit  
**Traducción:** JUnit

**CONCEPTO**  
Framework de pruebas para Java y la JVM, utilizado para definir, organizar y ejecutar pruebas.

**¿POR QUÉ ES CORRECTO?**  
Jupiter es el modelo de programación y motor de pruebas de esta familia.

**TECHNICAL ENGLISH**  
A testing framework for Java and JVM applications.

**SIMPLE ENGLISH**  
A framework for writing and running tests in Java.

---

### 123. TestNG

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-123-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** TestNG  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** TestNG  
**Traducción:** TestNG

**CONCEPTO**  
Framework de pruebas para Java que admite configuraciones, agrupación, parametrización y dependencias entre pruebas.

**EJEMPLO PRÁCTICO**  
Ejecutar grupos definidos en testng.xml.

**TECHNICAL ENGLISH**  
A Java testing framework supporting grouping, configuration, parameterization, and test dependencies.

**SIMPLE ENGLISH**  
A Java framework for organizing and running tests.

#### QA-123-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué framework se reconoce por estas características?

**ESCENARIO PRÁCTICO**  
En un proyecto Java, QA usa @DataProvider y una configuración XML de suites con grupos y métodos dependientes.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** TestNG  
**Traducción:** TestNG

**CONCEPTO**  
Framework de pruebas para Java que admite configuraciones, agrupación, parametrización y dependencias entre pruebas.

**¿POR QUÉ ES CORRECTO?**  
La combinación de DataProvider, configuración XML y dependencias es característica de TestNG.

**TECHNICAL ENGLISH**  
A Java testing framework supporting grouping, configuration, parameterization, and test dependencies.

**SIMPLE ENGLISH**  
A Java framework for organizing and running tests.

---

### 124. pytest

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-124-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** pytest  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** pytest  
**Traducción:** pytest

**CONCEPTO**  
Framework de pruebas para Python con descubrimiento de tests, fixtures y parametrización.

**EJEMPLO PRÁCTICO**  
Usar @pytest.mark.parametrize.

**TECHNICAL ENGLISH**  
A Python testing framework supporting test discovery, fixtures, and parameterization.

**SIMPLE ENGLISH**  
A framework for writing and running Python tests.

#### QA-124-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué framework utiliza?

**ESCENARIO PRÁCTICO**  
Un proyecto Python descubre funciones test_ automáticamente, utiliza assert directamente, ofrece fixtures inyectadas por nombre y parametrización con mark.parametrize.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** pytest  
**Traducción:** pytest

**CONCEPTO**  
Framework de pruebas para Python con descubrimiento de tests, fixtures y parametrización.

**¿POR QUÉ ES CORRECTO?**  
La combinación de descubrimiento, aserciones nativas y fixtures inyectadas caracteriza pytest.

**TECHNICAL ENGLISH**  
A Python testing framework supporting test discovery, fixtures, and parameterization.

**SIMPLE ENGLISH**  
A framework for writing and running Python tests.

---

### 125. CI/CD

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-125-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** CI/CD  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** CI/CD  
**Traducción:** Integración y entrega o despliegue continuos
**Nombre completo:** Continuous Integration / Continuous Delivery or Continuous Deployment

**CONCEPTO**  
Prácticas para integrar cambios frecuentemente y automatizar su validación y entrega; el despliegue puede ser automático según el modelo.

**EJEMPLO PRÁCTICO**  
Validar cada cambio y preparar una versión publicable.

**TECHNICAL ENGLISH**  
Practices for frequent integration and automated delivery or deployment of validated changes.

**SIMPLE ENGLISH**  
Automatically integrating, checking, and preparing code for release.

#### QA-125-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué conjunto de prácticas es?

**ESCENARIO PRÁCTICO**  
Cada cambio integrado dispara compilación y pruebas; si pasa, queda listo para publicar o se despliega automáticamente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** CI/CD  
**Traducción:** Integración y entrega o despliegue continuos
**Nombre completo:** Continuous Integration / Continuous Delivery or Continuous Deployment

**CONCEPTO**  
Prácticas para integrar cambios frecuentemente y automatizar su validación y entrega; el despliegue puede ser automático según el modelo.

**¿POR QUÉ ES CORRECTO?**  
Combina integración continua con entrega o despliegue continuos.

**TECHNICAL ENGLISH**  
Practices for frequent integration and automated delivery or deployment of validated changes.

**SIMPLE ENGLISH**  
Automatically integrating, checking, and preparing code for release.

---

### 126. Pipeline

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-126-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Pipeline  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Pipeline  
**Traducción:** Flujo automatizado

**CONCEPTO**  
Secuencia o grafo de trabajos automatizados que ejecutan etapas como construcción, pruebas y entrega.

**EJEMPLO PRÁCTICO**  
Jobs de build, test y deploy.

**TECHNICAL ENGLISH**  
An automated workflow of jobs for building, testing, and delivering software.

**SIMPLE ENGLISH**  
A series of automated jobs for building and checking software.

#### QA-126-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué estructura ejecuta?

**ESCENARIO PRÁCTICO**  
El sistema ejecuta trabajos dependientes: instala paquetes, compila, prueba y luego publica.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Pipeline  
**Traducción:** Flujo automatizado

**CONCEPTO**  
Secuencia o grafo de trabajos automatizados que ejecutan etapas como construcción, pruebas y entrega.

**¿POR QUÉ ES CORRECTO?**  
Es un flujo de trabajos automatizados, no la filosofía CI/CD completa.

**TECHNICAL ENGLISH**  
An automated workflow of jobs for building, testing, and delivering software.

**SIMPLE ENGLISH**  
A series of automated jobs for building and checking software.

---

### 127. Build

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-127-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Build  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Build  
**Traducción:** Construcción / versión generada

**CONCEPTO**  
Proceso de transformar fuentes en un producto ejecutable o distribuible, o el resultado identificado de ese proceso.

**EJEMPLO PRÁCTICO**  
Compilar una aplicación y generar la versión 1.2.3.

**TECHNICAL ENGLISH**  
The process of producing executable or distributable software, or its resulting version.

**SIMPLE ENGLISH**  
Creating a runnable version of software, or that version itself.

#### QA-127-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Cómo se llama comúnmente ese resultado?

**ESCENARIO PRÁCTICO**  
QA recibe una versión numerada creada al compilar el código y resolver dependencias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Build  
**Traducción:** Construcción / versión generada

**CONCEPTO**  
Proceso de transformar fuentes en un producto ejecutable o distribuible, o el resultado identificado de ese proceso.

**¿POR QUÉ ES CORRECTO?**  
Es una construcción concreta del software; el término también designa el proceso.

**TECHNICAL ENGLISH**  
The process of producing executable or distributable software, or its resulting version.

**SIMPLE ENGLISH**  
Creating a runnable version of software, or that version itself.

---

### 128. Artifact

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-128-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Artifact  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Artifact  
**Traducción:** Artefacto generado

**CONCEPTO**  
Archivo o resultado producido por una actividad y conservado para usarlo, distribuirlo o consultarlo posteriormente.

**EJEMPLO PRÁCTICO**  
Un paquete .jar o un reporte HTML del pipeline.

**TECHNICAL ENGLISH**  
An output file or work product produced and retained by a process.

**SIMPLE ENGLISH**  
A file or output created by a process.

#### QA-128-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Cómo se llaman estos outputs?

**ESCENARIO PRÁCTICO**  
El pipeline conserva un archivo ZIP compilado y un reporte de resultados para descargarlos después.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Artifact  
**Traducción:** Artefacto generado

**CONCEPTO**  
Archivo o resultado producido por una actividad y conservado para usarlo, distribuirlo o consultarlo posteriormente.

**¿POR QUÉ ES CORRECTO?**  
Son productos conservados de la ejecución, no la ejecución misma.

**TECHNICAL ENGLISH**  
An output file or work product produced and retained by a process.

**SIMPLE ENGLISH**  
A file or output created by a process.

---

### 129. Headless Browser

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-129-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Headless Browser  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Headless Browser  
**Traducción:** Navegador sin interfaz gráfica

**CONCEPTO**  
Navegador que ejecuta páginas sin mostrar una ventana gráfica convencional.

**EJEMPLO PRÁCTICO**  
Ejecutar Chromium sin ventana en CI.

**TECHNICAL ENGLISH**  
A browser running without a conventional visible graphical interface.

**SIMPLE ENGLISH**  
A browser that runs without showing its window.

#### QA-129-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué modo de navegador usa?

**ESCENARIO PRÁCTICO**  
El servidor ejecuta pruebas web con un motor real, pero no se abre ninguna ventana en pantalla.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Headless Browser  
**Traducción:** Navegador sin interfaz gráfica

**CONCEPTO**  
Navegador que ejecuta páginas sin mostrar una ventana gráfica convencional.

**¿POR QUÉ ES CORRECTO?**  
Funciona sin interfaz gráfica visible, no sin motor de navegador.

**TECHNICAL ENGLISH**  
A browser running without a conventional visible graphical interface.

**SIMPLE ENGLISH**  
A browser that runs without showing its window.

---

### 130. Locator

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-130-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Locator  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Locator  
**Traducción:** Localizador

**CONCEPTO**  
Mecanismo u objeto que permite encontrar y operar elementos de una interfaz, según la herramienta.

**EJEMPLO PRÁCTICO**  
page.getByRole('button', {name: 'Save'}).

**TECHNICAL ENGLISH**  
A mechanism or object used to identify and interact with interface elements.

**SIMPLE ENGLISH**  
A way to find an element for a test.

#### QA-130-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué objeto es?

**ESCENARIO PRÁCTICO**  
En Playwright, QA guarda el objeto retornado por getByRole y luego usa click(); el objeto vuelve a resolver el elemento cuando hace falta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Locator  
**Traducción:** Localizador

**CONCEPTO**  
Mecanismo u objeto que permite encontrar y operar elementos de una interfaz, según la herramienta.

**¿POR QUÉ ES CORRECTO?**  
Representa una búsqueda de elemento y sus operaciones, no solo una expresión CSS.

**TECHNICAL ENGLISH**  
A mechanism or object used to identify and interact with interface elements.

**SIMPLE ENGLISH**  
A way to find an element for a test.

---

### 131. Selector

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-131-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Selector  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Selector  
**Traducción:** Selector

**CONCEPTO**  
Expresión o criterio que identifica elementos de una interfaz, por ejemplo CSS o XPath.

**EJEMPLO PRÁCTICO**  
CSS: input[name="email"].

**TECHNICAL ENGLISH**  
An expression or criterion used to match elements in an interface.

**SIMPLE ENGLISH**  
A rule that identifies an element on a page.

#### QA-131-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué tipo de expresión creó?

**ESCENARIO PRÁCTICO**  
QA escribe #submit-order para indicar qué nodo HTML debe encontrar la herramienta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Selector  
**Traducción:** Selector

**CONCEPTO**  
Expresión o criterio que identifica elementos de una interfaz, por ejemplo CSS o XPath.

**¿POR QUÉ ES CORRECTO?**  
Es un criterio de coincidencia para identificar elementos.

**TECHNICAL ENGLISH**  
An expression or criterion used to match elements in an interface.

**SIMPLE ENGLISH**  
A rule that identifies an element on a page.

---

### 132. Assertion

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-132-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Assertion  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Assertion  
**Traducción:** Aserción

**CONCEPTO**  
Comprobación explícita de que una condición o resultado observado satisface una expectativa.

**EJEMPLO PRÁCTICO**  
assert response.status_code == 200.

**TECHNICAL ENGLISH**  
An explicit check that a condition or observed result meets an expectation.

**SIMPLE ENGLISH**  
A check that something is true or matches the expected result.

#### QA-132-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué instrucción de prueba es?

**ESCENARIO PRÁCTICO**  
El script compara el total mostrado con 50.000 y falla si no coincide.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Assertion  
**Traducción:** Aserción

**CONCEPTO**  
Comprobación explícita de que una condición o resultado observado satisface una expectativa.

**¿POR QUÉ ES CORRECTO?**  
Evalúa una condición esperada y permite determinar el resultado.

**TECHNICAL ENGLISH**  
An explicit check that a condition or observed result meets an expectation.

**SIMPLE ENGLISH**  
A check that something is true or matches the expected result.

---

### 133. Test Script

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-133-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Test Script  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Script  
**Traducción:** Script de prueba

**CONCEPTO**  
Conjunto de instrucciones para realizar una prueba; en automatización, código que ejecuta acciones y comprobaciones.

**EJEMPLO PRÁCTICO**  
Código que inicia sesión y verifica el perfil.

**TECHNICAL ENGLISH**  
A set of instructions, often executable code, implementing a test procedure.

**SIMPLE ENGLISH**  
Instructions or code that run a test.

#### QA-133-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué artefacto ejecutable crea?

**ESCENARIO PRÁCTICO**  
QA crea un archivo Python que prepara datos, llama a una API y comprueba su respuesta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Script  
**Traducción:** Script de prueba

**CONCEPTO**  
Conjunto de instrucciones para realizar una prueba; en automatización, código que ejecuta acciones y comprobaciones.

**¿POR QUÉ ES CORRECTO?**  
Implementa una secuencia concreta de prueba.

**TECHNICAL ENGLISH**  
A set of instructions, often executable code, implementing a test procedure.

**SIMPLE ENGLISH**  
Instructions or code that run a test.

---

### 134. Page Object Model

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-134-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Page Object Model  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Page Object Model  
**Traducción:** Modelo de objetos de página

**CONCEPTO**  
Patrón que encapsula elementos y operaciones de páginas o vistas en objetos reutilizables.

**EJEMPLO PRÁCTICO**  
LoginPage con un método signIn().

**TECHNICAL ENGLISH**  
A design pattern encapsulating page elements and interactions in reusable objects.

**SIMPLE ENGLISH**  
Organizing page actions in reusable objects instead of repeating them in tests.

#### QA-134-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué patrón aplica?

**ESCENARIO PRÁCTICO**  
QA mueve selectores y acciones de login a una clase compartida para que los tests no repitan detalles de interfaz.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Page Object Model  
**Traducción:** Modelo de objetos de página

**CONCEPTO**  
Patrón que encapsula elementos y operaciones de páginas o vistas en objetos reutilizables.

**¿POR QUÉ ES CORRECTO?**  
Encapsula la interacción con una vista para facilitar mantenimiento.

**TECHNICAL ENGLISH**  
A design pattern encapsulating page elements and interactions in reusable objects.

**SIMPLE ENGLISH**  
Organizing page actions in reusable objects instead of repeating them in tests.

---

### 135. Data-driven Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-135-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Data-driven Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Data-driven Testing  
**Traducción:** Pruebas dirigidas por datos

**CONCEPTO**  
Enfoque que ejecuta la misma lógica de prueba con diferentes conjuntos de datos y expectativas.

**EJEMPLO PRÁCTICO**  
Probar credenciales desde una tabla de usuarios.

**TECHNICAL ENGLISH**  
An approach that runs common test logic with multiple data sets and expected outcomes.

**SIMPLE ENGLISH**  
Running the same test with different data.

#### QA-135-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
Una única función prueba 20 combinaciones de montos y resultados esperados cargados de un CSV.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Data-driven Testing  
**Traducción:** Pruebas dirigidas por datos

**CONCEPTO**  
Enfoque que ejecuta la misma lógica de prueba con diferentes conjuntos de datos y expectativas.

**¿POR QUÉ ES CORRECTO?**  
La lógica se mantiene y cambian los datos parametrizados.

**TECHNICAL ENGLISH**  
An approach that runs common test logic with multiple data sets and expected outcomes.

**SIMPLE ENGLISH**  
Running the same test with different data.

---

### 136. Keyword-driven Testing

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-136-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Keyword-driven Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Keyword-driven Testing  
**Traducción:** Pruebas dirigidas por palabras clave

**CONCEPTO**  
Enfoque que expresa acciones de prueba mediante palabras clave asociadas a implementaciones reutilizables.

**EJEMPLO PRÁCTICO**  
OPEN_BROWSER, LOGIN y CHECK_TITLE.

**TECHNICAL ENGLISH**  
An approach expressing tests as keywords mapped to reusable implementations.

**SIMPLE ENGLISH**  
Building tests from reusable named actions.

#### QA-136-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué enfoque emplea?

**ESCENARIO PRÁCTICO**  
Un analista arma casos en una tabla usando acciones nombradas que el framework traduce a funciones ejecutables.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Keyword-driven Testing  
**Traducción:** Pruebas dirigidas por palabras clave

**CONCEPTO**  
Enfoque que expresa acciones de prueba mediante palabras clave asociadas a implementaciones reutilizables.

**¿POR QUÉ ES CORRECTO?**  
Las acciones se representan mediante palabras clave reutilizables.

**TECHNICAL ENGLISH**  
An approach expressing tests as keywords mapped to reusable implementations.

**SIMPLE ENGLISH**  
Building tests from reusable named actions.

---

### 137. BDD

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-137-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** BDD  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** BDD  
**Traducción:** Desarrollo guiado por comportamiento
**Nombre completo:** Behavior-Driven Development

**CONCEPTO**  
Enfoque colaborativo que define comportamiento esperado mediante conversaciones y ejemplos compartidos.

**EJEMPLO PRÁCTICO**  
Conversar sobre devoluciones y acordar ejemplos concretos.

**TECHNICAL ENGLISH**  
A collaborative development approach using examples to specify expected behavior.

**SIMPLE ENGLISH**  
Developing software through shared examples of expected behavior.

#### QA-137-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué enfoque aplican?

**ESCENARIO PRÁCTICO**  
Negocio, QA y desarrollo discuten ejemplos de comportamiento antes de implementar una historia y los usan como especificación compartida.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** BDD  
**Traducción:** Desarrollo guiado por comportamiento
**Nombre completo:** Behavior-Driven Development

**CONCEPTO**  
Enfoque colaborativo que define comportamiento esperado mediante conversaciones y ejemplos compartidos.

**¿POR QUÉ ES CORRECTO?**  
El centro es la colaboración y ejemplos de comportamiento, no una herramienta específica.

**TECHNICAL ENGLISH**  
A collaborative development approach using examples to specify expected behavior.

**SIMPLE ENGLISH**  
Developing software through shared examples of expected behavior.

---

### 138. Gherkin

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-138-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Gherkin  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Gherkin  
**Traducción:** Gherkin

**CONCEPTO**  
Lenguaje estructurado para expresar características y escenarios mediante palabras como Given, When y Then.

**EJEMPLO PRÁCTICO**  
Given a valid account, When I log in, Then I see my profile.

**TECHNICAL ENGLISH**  
A structured language for describing features and behavioral scenarios.

**SIMPLE ENGLISH**  
A language for writing scenarios with Given, When, and Then.

#### QA-138-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué lenguaje de especificación usa?

**ESCENARIO PRÁCTICO**  
Un archivo .feature contiene Feature, Scenario, Given, When y Then.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Gherkin  
**Traducción:** Gherkin

**CONCEPTO**  
Lenguaje estructurado para expresar características y escenarios mediante palabras como Given, When y Then.

**¿POR QUÉ ES CORRECTO?**  
Las palabras clave y estructura pertenecen a Gherkin.

**TECHNICAL ENGLISH**  
A structured language for describing features and behavioral scenarios.

**SIMPLE ENGLISH**  
A language for writing scenarios with Given, When, and Then.

---

### 139. Cucumber

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test Automation

#### QA-139-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** Cucumber  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Cucumber  
**Traducción:** Cucumber

**CONCEPTO**  
Herramienta que interpreta escenarios Gherkin y vincula sus pasos con código ejecutable.

**EJEMPLO PRÁCTICO**  
Vincular Given a una función de preparación de datos.

**TECHNICAL ENGLISH**  
A tool that executes Gherkin scenarios through matching step definitions.

**SIMPLE ENGLISH**  
A tool that connects Gherkin steps to executable tests.

#### QA-139-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué herramienta es?

**ESCENARIO PRÁCTICO**  
Un equipo utiliza el runner clásico de BDD que conecta pasos escritos en Gherkin con step definitions y se distribuye para Java, JavaScript y Ruby.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Cucumber  
**Traducción:** Cucumber

**CONCEPTO**  
Herramienta que interpreta escenarios Gherkin y vincula sus pasos con código ejecutable.

**¿POR QUÉ ES CORRECTO?**  
El runner ejecuta escenarios Gherkin mediante definiciones de pasos; no es el lenguaje mismo.

**TECHNICAL ENGLISH**  
A tool that executes Gherkin scenarios through matching step definitions.

**SIMPLE ENGLISH**  
A tool that connects Gherkin steps to executable tests.

---

### 140. TDD

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test Automation

#### QA-140-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Título:** TDD  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** TDD  
**Traducción:** Desarrollo guiado por pruebas
**Nombre completo:** Test-Driven Development

**CONCEPTO**  
Práctica de desarrollo que escribe una prueba fallida, implementa lo necesario para aprobarla y refactoriza.

**EJEMPLO PRÁCTICO**  
Red → Green → Refactor para una función.

**TECHNICAL ENGLISH**  
A development practice using a failing test, minimal implementation, and refactoring cycle.

**SIMPLE ENGLISH**  
Write a failing test, make it pass, then improve the code.

#### QA-140-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Automation  
**Categoría:** AUTOMATION / TOOL  
**Pregunta:** ¿Qué práctica es?

**ESCENARIO PRÁCTICO**  
Antes de implementar una regla, el desarrollador escribe una prueba que falla, programa lo mínimo y mejora el código conservando las pruebas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** TDD  
**Traducción:** Desarrollo guiado por pruebas
**Nombre completo:** Test-Driven Development

**CONCEPTO**  
Práctica de desarrollo que escribe una prueba fallida, implementa lo necesario para aprobarla y refactoriza.

**¿POR QUÉ ES CORRECTO?**  
El ciclo de prueba primero, aprobación y refactorización caracteriza TDD.

**TECHNICAL ENGLISH**  
A development practice using a failing test, minimal implementation, and refactoring cycle.

**SIMPLE ENGLISH**  
Write a failing test, make it pass, then improve the code.

---


## Desarrollo guiado y dobles de prueba

**Consulta técnica del módulo:** [ISTQB Glossary](https://glossary.istqb.org/) · documentación de las herramientas (ver referencias al final).

### 141. ATDD

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test-Driven Practices and Doubles

#### QA-141-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** ATDD  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** ATDD  
**Traducción:** Desarrollo guiado por pruebas de aceptación
**Nombre completo:** Acceptance Test-Driven Development

**CONCEPTO**  
Enfoque colaborativo que define pruebas de aceptación antes de implementar una funcionalidad.

**EJEMPLO PRÁCTICO**  
Acordar pruebas de aceptación de un cupón antes de programarlo.

**TECHNICAL ENGLISH**  
A collaborative approach defining acceptance tests before feature implementation.

**SIMPLE ENGLISH**  
Agreeing on acceptance tests before building a feature.

#### QA-141-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué enfoque se centra específicamente en esas pruebas previas?

**ESCENARIO PRÁCTICO**  
Negocio, QA y desarrollo acuerdan ejemplos verificables a nivel de aceptación antes de construir la historia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** ATDD  
**Traducción:** Desarrollo guiado por pruebas de aceptación
**Nombre completo:** Acceptance Test-Driven Development

**CONCEPTO**  
Enfoque colaborativo que define pruebas de aceptación antes de implementar una funcionalidad.

**¿POR QUÉ ES CORRECTO?**  
Las pruebas de aceptación guían la implementación desde el comienzo.

**TECHNICAL ENGLISH**  
A collaborative approach defining acceptance tests before feature implementation.

**SIMPLE ENGLISH**  
Agreeing on acceptance tests before building a feature.

---

### 142. Mock

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test-Driven Practices and Doubles

#### QA-142-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Mock  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Mock  
**Traducción:** Doble con expectativas de interacción

**CONCEPTO**  
Doble de prueba utilizado para verificar interacciones esperadas con una dependencia; algunos frameworks usan el nombre más ampliamente.

**EJEMPLO PRÁCTICO**  
Verificar que sendEmail() se invoque una vez con el destinatario correcto.

**TECHNICAL ENGLISH**  
A test double configured to verify expected interactions with a dependency.

**SIMPLE ENGLISH**  
A replacement used to check how another object was called.

#### QA-142-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué tipo de doble según su propósito?

**ESCENARIO PRÁCTICO**  
Se configura una expectativa de llamada exacta al servicio de notificaciones y la prueba falla si no se cumple.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Mock  
**Traducción:** Doble con expectativas de interacción

**CONCEPTO**  
Doble de prueba utilizado para verificar interacciones esperadas con una dependencia; algunos frameworks usan el nombre más ampliamente.

**¿POR QUÉ ES CORRECTO?**  
Verifica interacciones esperadas; el nombre puede variar entre librerías.

**TECHNICAL ENGLISH**  
A test double configured to verify expected interactions with a dependency.

**SIMPLE ENGLISH**  
A replacement used to check how another object was called.

---

### 143. Stub

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test-Driven Practices and Doubles

#### QA-143-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Stub  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Stub  
**Traducción:** Doble con respuestas predefinidas

**CONCEPTO**  
Doble de prueba que proporciona respuestas controladas a llamadas, sin depender del servicio real.

**EJEMPLO PRÁCTICO**  
Devolver siempre saldo de 100 sin consultar el banco.

**TECHNICAL ENGLISH**  
A test double supplying predetermined responses to calls.

**SIMPLE ENGLISH**  
A replacement that returns prepared answers during tests.

#### QA-143-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué tipo de doble usa?

**ESCENARIO PRÁCTICO**  
QA reemplaza un servicio de tasas por un objeto que devuelve 4.000 sin verificar llamadas ni simular lógica completa.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Stub  
**Traducción:** Doble con respuestas predefinidas

**CONCEPTO**  
Doble de prueba que proporciona respuestas controladas a llamadas, sin depender del servicio real.

**¿POR QUÉ ES CORRECTO?**  
Su propósito es entregar respuestas controladas.

**TECHNICAL ENGLISH**  
A test double supplying predetermined responses to calls.

**SIMPLE ENGLISH**  
A replacement that returns prepared answers during tests.

---

### 144. Spy

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test-Driven Practices and Doubles

#### QA-144-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Spy  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Spy  
**Traducción:** Espía de prueba

**CONCEPTO**  
Doble o mecanismo que registra interacciones para inspeccionarlas después; puede delegar al comportamiento real.

**EJEMPLO PRÁCTICO**  
Registrar cuántas veces se llama a save().

**TECHNICAL ENGLISH**  
A test double or mechanism recording interactions for later inspection, possibly delegating real behavior.

**SIMPLE ENGLISH**  
An object that records calls so tests can inspect them.

#### QA-144-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué mecanismo usa?

**ESCENARIO PRÁCTICO**  
Un envoltorio deja funcionar el método original y registra argumentos y número de llamadas para revisarlos al final.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Spy  
**Traducción:** Espía de prueba

**CONCEPTO**  
Doble o mecanismo que registra interacciones para inspeccionarlas después; puede delegar al comportamiento real.

**¿POR QUÉ ES CORRECTO?**  
Observa y registra interacciones; no necesita sustituir todo el comportamiento.

**TECHNICAL ENGLISH**  
A test double or mechanism recording interactions for later inspection, possibly delegating real behavior.

**SIMPLE ENGLISH**  
An object that records calls so tests can inspect them.

---

### 145. Fake

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test-Driven Practices and Doubles

#### QA-145-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Fake  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Fake  
**Traducción:** Implementación alternativa de prueba

**CONCEPTO**  
Doble con implementación funcional simplificada, no apropiada para producción, que sustituye una dependencia.

**EJEMPLO PRÁCTICO**  
Repositorio en memoria en lugar de una base persistente.

**TECHNICAL ENGLISH**  
A working but simplified implementation used in place of a real dependency during tests.

**SIMPLE ENGLISH**  
A simpler working version of a real dependency for tests.

#### QA-145-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué doble usa?

**ESCENARIO PRÁCTICO**  
El equipo reemplaza la base real por un repositorio que almacena y recupera datos de una colección en memoria.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Fake  
**Traducción:** Implementación alternativa de prueba

**CONCEPTO**  
Doble con implementación funcional simplificada, no apropiada para producción, que sustituye una dependencia.

**¿POR QUÉ ES CORRECTO?**  
Tiene comportamiento funcional simplificado, no solo respuestas fijas.

**TECHNICAL ENGLISH**  
A working but simplified implementation used in place of a real dependency during tests.

**SIMPLE ENGLISH**  
A simpler working version of a real dependency for tests.

---

### 146. Test Double

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Test-Driven Practices and Doubles

#### QA-146-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Test Double  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Double  
**Traducción:** Doble de prueba

**CONCEPTO**  
Término general para un sustituto de una dependencia real utilizado durante las pruebas.

**EJEMPLO PRÁCTICO**  
Sustituir un proveedor de pagos por una implementación de prueba.

**TECHNICAL ENGLISH**  
A general term for a substitute used in place of a real test dependency.

**SIMPLE ENGLISH**  
Any replacement for a real dependency in a test.

#### QA-146-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué término agrupa todos esos sustitutos?

**ESCENARIO PRÁCTICO**  
QA sustituye servicios reales mediante stubs, mocks y fakes según la necesidad.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Double  
**Traducción:** Doble de prueba

**CONCEPTO**  
Término general para un sustituto de una dependencia real utilizado durante las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Es la categoría general de reemplazos para pruebas.

**TECHNICAL ENGLISH**  
A general term for a substitute used in place of a real test dependency.

**SIMPLE ENGLISH**  
Any replacement for a real dependency in a test.

---

### 147. Fixture

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Test-Driven Practices and Doubles

#### QA-147-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Título:** Fixture  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Fixture  
**Traducción:** Preparación reutilizable de prueba

**CONCEPTO**  
Datos, recursos o mecanismos que establecen un estado conocido para una prueba, y pueden encargarse de su limpieza.

**EJEMPLO PRÁCTICO**  
Crear un usuario antes de probar y eliminarlo al finalizar.

**TECHNICAL ENGLISH**  
Reusable setup or resources establishing a known test state, often with cleanup.

**SIMPLE ENGLISH**  
Setup that prepares a test and may clean up afterward.

#### QA-147-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test-Driven Practices and Doubles  
**Categoría:** AUTOMATION CONCEPT  
**Pregunta:** ¿Qué mecanismo reutilizable es?

**ESCENARIO PRÁCTICO**  
En pytest, una función prepara una conexión para los tests y la cierra al terminar.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Fixture  
**Traducción:** Preparación reutilizable de prueba

**CONCEPTO**  
Datos, recursos o mecanismos que establecen un estado conocido para una prueba, y pueden encargarse de su limpieza.

**¿POR QUÉ ES CORRECTO?**  
Gestiona la preparación y, cuando corresponde, la limpieza de recursos.

**TECHNICAL ENGLISH**  
Reusable setup or resources establishing a known test state, often with cleanup.

**SIMPLE ENGLISH**  
Setup that prepares a test and may clean up afterward.

---


## APIs y arquitectura de pruebas

**Consulta técnica del módulo:** [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference) · [Postman Docs](https://learning.postman.com/docs/getting-started/overview/) · [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)

### 148. API Testing

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-148-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** API Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** API Testing  
**Traducción:** Pruebas de API
**Nombre completo:** Application Programming Interface Testing

**CONCEPTO**  
Evaluación de interfaces programáticas, sus contratos, comportamiento, datos y atributos de calidad.

**EJEMPLO PRÁCTICO**  
Enviar una solicitud de creación de pedido y validar la respuesta.

**TECHNICAL ENGLISH**  
Testing programmatic interfaces for contract conformity, behavior, data, and quality characteristics.

**SIMPLE ENGLISH**  
Checking how applications communicate through their interfaces.

#### QA-148-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué área de prueba aplica?

**ESCENARIO PRÁCTICO**  
Sin abrir la interfaz gráfica, QA envía solicitudes al servicio de usuarios y verifica códigos, datos y permisos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** API Testing  
**Traducción:** Pruebas de API
**Nombre completo:** Application Programming Interface Testing

**CONCEPTO**  
Evaluación de interfaces programáticas, sus contratos, comportamiento, datos y atributos de calidad.

**¿POR QUÉ ES CORRECTO?**  
Se evalúa la interfaz programática directamente.

**TECHNICAL ENGLISH**  
Testing programmatic interfaces for contract conformity, behavior, data, and quality characteristics.

**SIMPLE ENGLISH**  
Checking how applications communicate through their interfaces.

---

### 149. Postman

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-149-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Postman  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Postman  
**Traducción:** Postman

**CONCEPTO**  
Plataforma que permite enviar solicitudes a APIs, organizar colecciones y automatizar comprobaciones.

**EJEMPLO PRÁCTICO**  
Crear una colección y usar pm.test().

**TECHNICAL ENGLISH**  
An API development and testing platform for sending requests, organizing collections, and running checks.

**SIMPLE ENGLISH**  
A tool for sending API requests and checking responses.

#### QA-149-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué herramienta emplea?

**ESCENARIO PRÁCTICO**  
QA utiliza una aplicación con colecciones, variables de entorno y scripts pm.test() para verificar respuestas HTTP.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Postman  
**Traducción:** Postman

**CONCEPTO**  
Plataforma que permite enviar solicitudes a APIs, organizar colecciones y automatizar comprobaciones.

**¿POR QUÉ ES CORRECTO?**  
La API de scripts pm y la gestión de colecciones caracterizan Postman.

**TECHNICAL ENGLISH**  
An API development and testing platform for sending requests, organizing collections, and running checks.

**SIMPLE ENGLISH**  
A tool for sending API requests and checking responses.

---

### 150. REST API

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-150-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** REST API  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** REST API  
**Traducción:** API REST
**Nombre completo:** Representational State Transfer Application Programming Interface

**CONCEPTO**  
Interfaz que sigue principios del estilo REST, como recursos, interfaz uniforme y comunicación sin estado de sesión del cliente en el servidor.

**EJEMPLO PRÁCTICO**  
GET /orders/42 obtiene la representación de un pedido.

**TECHNICAL ENGLISH**  
An API following REST architectural constraints, including resources, uniform interfaces, and stateless interactions.

**SIMPLE ENGLISH**  
An API that works with resources through a consistent interface.

#### QA-150-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué estilo de API pretende seguir?

**ESCENARIO PRÁCTICO**  
Un servicio expone recursos por URI, usa semántica HTTP e interacciones sin estado de sesión del cliente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** REST API  
**Traducción:** API REST
**Nombre completo:** Representational State Transfer Application Programming Interface

**CONCEPTO**  
Interfaz que sigue principios del estilo REST, como recursos, interfaz uniforme y comunicación sin estado de sesión del cliente en el servidor.

**¿POR QUÉ ES CORRECTO?**  
Combina recursos, interfaz uniforme y statelessness; usar HTTP por sí solo no basta.

**TECHNICAL ENGLISH**  
An API following REST architectural constraints, including resources, uniform interfaces, and stateless interactions.

**SIMPLE ENGLISH**  
An API that works with resources through a consistent interface.

---

### 151. GraphQL

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** API Testing and Architecture

#### QA-151-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** GraphQL  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** GraphQL  
**Traducción:** GraphQL

**CONCEPTO**  
Lenguaje de consulta para APIs y sistema de ejecución que permite solicitar campos definidos por un esquema tipado.

**EJEMPLO PRÁCTICO**  
Solicitar name y price de un producto mediante una consulta.

**TECHNICAL ENGLISH**  
A query language and execution system for APIs based on a typed schema.

**SIMPLE ENGLISH**  
An API language that lets clients ask for the fields they need.

#### QA-151-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué tecnología usa?

**ESCENARIO PRÁCTICO**  
El cliente envía una selección de campos anidados y el servidor devuelve solo los solicitados según un esquema tipado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** GraphQL  
**Traducción:** GraphQL

**CONCEPTO**  
Lenguaje de consulta para APIs y sistema de ejecución que permite solicitar campos definidos por un esquema tipado.

**¿POR QUÉ ES CORRECTO?**  
El cliente define campos de una consulta estructurada, característica de GraphQL.

**TECHNICAL ENGLISH**  
A query language and execution system for APIs based on a typed schema.

**SIMPLE ENGLISH**  
An API language that lets clients ask for the fields they need.

---

### 152. Endpoint

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-152-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Endpoint  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Endpoint  
**Traducción:** Punto de acceso

**CONCEPTO**  
Dirección o interfaz concreta donde se puede acceder a una operación o recurso de una API; en HTTP suele identificarse por método y ruta.

**EJEMPLO PRÁCTICO**  
GET /api/products/42.

**TECHNICAL ENGLISH**  
A specific API access point, often identified by an HTTP method and route.

**SIMPLE ENGLISH**  
A specific place where a client accesses an API operation.

#### QA-152-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Cómo denomina ese punto de acceso?

**ESCENARIO PRÁCTICO**  
QA documenta POST /api/orders como operación accesible para crear pedidos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Endpoint  
**Traducción:** Punto de acceso

**CONCEPTO**  
Dirección o interfaz concreta donde se puede acceder a una operación o recurso de una API; en HTTP suele identificarse por método y ruta.

**¿POR QUÉ ES CORRECTO?**  
Identifica una operación disponible a través de la interfaz.

**TECHNICAL ENGLISH**  
A specific API access point, often identified by an HTTP method and route.

**SIMPLE ENGLISH**  
A specific place where a client accesses an API operation.

---

### 153. Request

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-153-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Request  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Request  
**Traducción:** Solicitud

**CONCEPTO**  
Mensaje enviado por un cliente para pedir una operación o representación al servidor.

**EJEMPLO PRÁCTICO**  
POST /users con datos de un usuario.

**TECHNICAL ENGLISH**  
A message sent by a client asking a server to perform an operation or provide a resource.

**SIMPLE ENGLISH**  
A message a client sends to a server.

#### QA-153-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué mensaje está enviando?

**ESCENARIO PRÁCTICO**  
La aplicación envía al servidor método, URL, encabezados y datos de registro.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Request  
**Traducción:** Solicitud

**CONCEPTO**  
Mensaje enviado por un cliente para pedir una operación o representación al servidor.

**¿POR QUÉ ES CORRECTO?**  
Es el mensaje de entrada desde el cliente hacia el servidor.

**TECHNICAL ENGLISH**  
A message sent by a client asking a server to perform an operation or provide a resource.

**SIMPLE ENGLISH**  
A message a client sends to a server.

---

### 154. Response

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-154-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Response  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Response  
**Traducción:** Respuesta

**CONCEPTO**  
Mensaje devuelto por el servidor al cliente como resultado de una solicitud.

**EJEMPLO PRÁCTICO**  
HTTP 201 con el identificador creado.

**TECHNICAL ENGLISH**  
A message returned by a server in response to a client request.

**SIMPLE ENGLISH**  
A message the server sends back to the client.

#### QA-154-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué mensaje recibió?

**ESCENARIO PRÁCTICO**  
Tras solicitar un pedido, el cliente recibe estado HTTP, encabezados y un cuerpo con sus datos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Response  
**Traducción:** Respuesta

**CONCEPTO**  
Mensaje devuelto por el servidor al cliente como resultado de una solicitud.

**¿POR QUÉ ES CORRECTO?**  
Es el mensaje de retorno del servidor.

**TECHNICAL ENGLISH**  
A message returned by a server in response to a client request.

**SIMPLE ENGLISH**  
A message the server sends back to the client.

---

### 155. Payload

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-155-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Payload  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Payload  
**Traducción:** Carga útil

**CONCEPTO**  
Datos principales transportados por un mensaje, diferenciados de la información de control del protocolo.

**EJEMPLO PRÁCTICO**  
Un objeto con email y password en el cuerpo de una solicitud de prueba.

**TECHNICAL ENGLISH**  
The application data carried by a message, distinct from protocol control information.

**SIMPLE ENGLISH**  
The main data carried in a message.

#### QA-155-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué parte de los datos cambia?

**ESCENARIO PRÁCTICO**  
QA modifica solo los campos del objeto JSON enviado, sin cambiar método, URL ni encabezados.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Payload  
**Traducción:** Carga útil

**CONCEPTO**  
Datos principales transportados por un mensaje, diferenciados de la información de control del protocolo.

**¿POR QUÉ ES CORRECTO?**  
Son los datos de aplicación que transporta el mensaje.

**TECHNICAL ENGLISH**  
The application data carried by a message, distinct from protocol control information.

**SIMPLE ENGLISH**  
The main data carried in a message.

---

### 156. JSON

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-156-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** JSON  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** JSON  
**Traducción:** JSON
**Nombre completo:** JavaScript Object Notation

**CONCEPTO**  
Formato textual de intercambio de datos basado en valores como objetos, arreglos, cadenas, números, booleanos y null.

**EJEMPLO PRÁCTICO**  
{"id":42,"active":true}.

**TECHNICAL ENGLISH**  
A text-based data interchange format supporting objects, arrays, and primitive values.

**SIMPLE ENGLISH**  
A text format for exchanging structured data.

#### QA-156-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué formato de datos usa?

**ESCENARIO PRÁCTICO**  
Una respuesta representa datos con llaves, pares clave-valor, cadenas entre comillas dobles y arreglos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** JSON  
**Traducción:** JSON
**Nombre completo:** JavaScript Object Notation

**CONCEPTO**  
Formato textual de intercambio de datos basado en valores como objetos, arreglos, cadenas, números, booleanos y null.

**¿POR QUÉ ES CORRECTO?**  
La estructura descrita corresponde a JSON.

**TECHNICAL ENGLISH**  
A text-based data interchange format supporting objects, arrays, and primitive values.

**SIMPLE ENGLISH**  
A text format for exchanging structured data.

---

### 157. HTTP Status Code

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-157-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** HTTP Status Code  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** HTTP Status Code  
**Traducción:** Código de estado HTTP
**Nombre completo:** Hypertext Transfer Protocol Status Code

**CONCEPTO**  
Número de tres dígitos de la respuesta HTTP que comunica la semántica general del resultado de una solicitud.

**EJEMPLO PRÁCTICO**  
404 indica que el recurso no se encontró.

**TECHNICAL ENGLISH**  
A three-digit HTTP response code indicating the result semantics of a request.

**SIMPLE ENGLISH**  
A number that tells the client what happened to an HTTP request.

#### QA-157-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué parte de la respuesta verifica?

**ESCENARIO PRÁCTICO**  
QA comprueba si la creación devuelve 201 y si una solicitud inválida devuelve 400 según el contrato.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** HTTP Status Code  
**Traducción:** Código de estado HTTP
**Nombre completo:** Hypertext Transfer Protocol Status Code

**CONCEPTO**  
Número de tres dígitos de la respuesta HTTP que comunica la semántica general del resultado de una solicitud.

**¿POR QUÉ ES CORRECTO?**  
Son códigos numéricos de estado del protocolo HTTP.

**TECHNICAL ENGLISH**  
A three-digit HTTP response code indicating the result semantics of a request.

**SIMPLE ENGLISH**  
A number that tells the client what happened to an HTTP request.

---

### 158. Authentication

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-158-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Authentication  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Authentication  
**Traducción:** Autenticación

**CONCEPTO**  
Proceso de verificar la identidad declarada de un usuario, servicio u otra entidad.

**EJEMPLO PRÁCTICO**  
Iniciar sesión con credenciales válidas.

**TECHNICAL ENGLISH**  
The process of verifying a claimed identity.

**SIMPLE ENGLISH**  
Checking who someone or something is.

#### QA-158-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué proceso ejecuta?

**ESCENARIO PRÁCTICO**  
El servidor verifica contraseña y segundo factor para confirmar quién realiza una solicitud.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Authentication  
**Traducción:** Autenticación

**CONCEPTO**  
Proceso de verificar la identidad declarada de un usuario, servicio u otra entidad.

**¿POR QUÉ ES CORRECTO?**  
Comprueba identidad, no determina todavía qué acciones están permitidas.

**TECHNICAL ENGLISH**  
The process of verifying a claimed identity.

**SIMPLE ENGLISH**  
Checking who someone or something is.

---

### 159. Authorization

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-159-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Authorization  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Authorization  
**Traducción:** Autorización

**CONCEPTO**  
Proceso de determinar qué recursos u operaciones puede usar una entidad según sus permisos.

**EJEMPLO PRÁCTICO**  
Permitir eliminar usuarios solo a administradores.

**TECHNICAL ENGLISH**  
Determining which resources or actions an entity is permitted to access.

**SIMPLE ENGLISH**  
Checking what an identified user is allowed to do.

#### QA-159-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué control aplica?

**ESCENARIO PRÁCTICO**  
Una persona ya inició sesión, pero el servidor comprueba si su rol permite modificar una factura.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Authorization  
**Traducción:** Autorización

**CONCEPTO**  
Proceso de determinar qué recursos u operaciones puede usar una entidad según sus permisos.

**¿POR QUÉ ES CORRECTO?**  
Evalúa permisos para una acción después de identificar a la entidad cuando corresponde.

**TECHNICAL ENGLISH**  
Determining which resources or actions an entity is permitted to access.

**SIMPLE ENGLISH**  
Checking what an identified user is allowed to do.

---

### 160. Token

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-160-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Token  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Token  
**Traducción:** Token

**CONCEPTO**  
Valor utilizado para representar información o credenciales en un protocolo; en APIs puede demostrar acceso autorizado o identificar una sesión.

**EJEMPLO PRÁCTICO**  
Enviar un bearer token de prueba en Authorization.

**TECHNICAL ENGLISH**  
A value representing information or credentials, often used to support API access or sessions.

**SIMPLE ENGLISH**  
A value that can represent access or session information.

#### QA-160-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Cómo se llama ese valor?

**ESCENARIO PRÁCTICO**  
Tras iniciar sesión, el cliente recibe una cadena que envía en solicitudes posteriores para acreditar su acceso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Token  
**Traducción:** Token

**CONCEPTO**  
Valor utilizado para representar información o credenciales en un protocolo; en APIs puede demostrar acceso autorizado o identificar una sesión.

**¿POR QUÉ ES CORRECTO?**  
Representa información de acceso; no tiene que ser un JWT.

**TECHNICAL ENGLISH**  
A value representing information or credentials, often used to support API access or sessions.

**SIMPLE ENGLISH**  
A value that can represent access or session information.

---

### 161. Rate Limiting

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-161-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Rate Limiting  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Rate Limiting  
**Traducción:** Limitación de tasa

**CONCEPTO**  
Control que restringe cuántas solicitudes puede realizar un cliente o grupo durante un intervalo o según una política.

**EJEMPLO PRÁCTICO**  
Máximo 100 solicitudes por minuto por cliente.

**TECHNICAL ENGLISH**  
A control limiting request rates according to a defined policy.

**SIMPLE ENGLISH**  
Limiting how many requests a client can make in a period.

#### QA-161-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué mecanismo se verifica?

**ESCENARIO PRÁCTICO**  
Una API permite 60 solicitudes por minuto y responde 429 al superar la cuota establecida.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Rate Limiting  
**Traducción:** Limitación de tasa

**CONCEPTO**  
Control que restringe cuántas solicitudes puede realizar un cliente o grupo durante un intervalo o según una política.

**¿POR QUÉ ES CORRECTO?**  
Restringe la frecuencia de solicitudes.

**TECHNICAL ENGLISH**  
A control limiting request rates according to a defined policy.

**SIMPLE ENGLISH**  
Limiting how many requests a client can make in a period.

---

### 162. Timeout

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-162-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Timeout  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Timeout  
**Traducción:** Tiempo de espera máximo

**CONCEPTO**  
Límite temporal tras el cual una operación deja de esperar y se trata como no completada a tiempo.

**EJEMPLO PRÁCTICO**  
Abortar una solicitud que no responde en 5 segundos.

**TECHNICAL ENGLISH**  
A time limit after which waiting for an operation is stopped.

**SIMPLE ENGLISH**  
The maximum time to wait for an operation.

#### QA-162-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué límite se alcanzó?

**ESCENARIO PRÁCTICO**  
El cliente interrumpe la espera si el servicio no responde en tres segundos y muestra un error controlado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Timeout  
**Traducción:** Tiempo de espera máximo

**CONCEPTO**  
Límite temporal tras el cual una operación deja de esperar y se trata como no completada a tiempo.

**¿POR QUÉ ES CORRECTO?**  
La espera terminó por superar un límite temporal.

**TECHNICAL ENGLISH**  
A time limit after which waiting for an operation is stopped.

**SIMPLE ENGLISH**  
The maximum time to wait for an operation.

---

### 163. Retry

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-163-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Retry  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Retry  
**Traducción:** Reintento

**CONCEPTO**  
Nuevo intento de una operación tras una condición de fallo o resultado transitorio, conforme a una política definida.

**EJEMPLO PRÁCTICO**  
Repetir una consulta tras un error transitorio con espera progresiva.

**TECHNICAL ENGLISH**  
A repeated attempt at an operation after a qualifying failure or transient condition.

**SIMPLE ENGLISH**  
Trying an operation again after a temporary problem.

#### QA-163-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué mecanismo utiliza?

**ESCENARIO PRÁCTICO**  
Un cliente vuelve a ejecutar una lectura fallida tras esperar un intervalo y limita el total a tres intentos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Retry  
**Traducción:** Reintento

**CONCEPTO**  
Nuevo intento de una operación tras una condición de fallo o resultado transitorio, conforme a una política definida.

**¿POR QUÉ ES CORRECTO?**  
Repite la operación bajo una política; las escrituras requieren cuidado con duplicados.

**TECHNICAL ENGLISH**  
A repeated attempt at an operation after a qualifying failure or transient condition.

**SIMPLE ENGLISH**  
Trying an operation again after a temporary problem.

---

### 164. Test Pyramid

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** API Testing and Architecture

#### QA-164-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Título:** Test Pyramid  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Pyramid  
**Traducción:** Pirámide de pruebas

**CONCEPTO**  
Modelo orientativo que propone muchas pruebas rápidas de bajo nivel y menos pruebas de alto nivel, según el contexto.

**EJEMPLO PRÁCTICO**  
Muchos tests de componentes, menos de integración y pocos E2E.

**TECHNICAL ENGLISH**  
A heuristic model favoring many fast low-level tests and fewer high-level tests.

**SIMPLE ENGLISH**  
A model with many small fast tests and fewer large slow tests.

#### QA-164-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API Testing and Architecture  
**Categoría:** API / TEST CONCEPT  
**Pregunta:** ¿Qué modelo aplica?

**ESCENARIO PRÁCTICO**  
El equipo evita cubrir todo con navegador y distribuye el esfuerzo en una base amplia de pruebas pequeñas y una cima reducida de flujos completos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Pyramid  
**Traducción:** Pirámide de pruebas

**CONCEPTO**  
Modelo orientativo que propone muchas pruebas rápidas de bajo nivel y menos pruebas de alto nivel, según el contexto.

**¿POR QUÉ ES CORRECTO?**  
Distribuye pruebas por niveles y costo; no impone una proporción universal.

**TECHNICAL ENGLISH**  
A heuristic model favoring many fast low-level tests and fewer high-level tests.

**SIMPLE ENGLISH**  
A model with many small fast tests and fewer large slow tests.

---


## Git, entornos y operaciones

**Consulta técnica del módulo:** [Git documentation](https://git-scm.com/docs/git) · [Docker glossary](https://docs.docker.com/reference/glossary/) · documentación de cada tecnología.

### 165. Repository

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-165-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Repository  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Repository  
**Traducción:** Repositorio

**CONCEPTO**  
Almacén de archivos de un proyecto y, en control de versiones, su historial y metadatos relacionados.

**EJEMPLO PRÁCTICO**  
Clonar el repositorio de pruebas automatizadas.

**TECHNICAL ENGLISH**  
A storage location for project files and their version history and metadata.

**SIMPLE ENGLISH**  
A place where project files and their history are stored.

#### QA-165-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué recurso ha clonado?

**ESCENARIO PRÁCTICO**  
QA obtiene una copia local con código, commits e historial del proyecto desde un servidor Git.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Repository  
**Traducción:** Repositorio

**CONCEPTO**  
Almacén de archivos de un proyecto y, en control de versiones, su historial y metadatos relacionados.

**¿POR QUÉ ES CORRECTO?**  
Contiene archivos y datos del control de versiones.

**TECHNICAL ENGLISH**  
A storage location for project files and their version history and metadata.

**SIMPLE ENGLISH**  
A place where project files and their history are stored.

---

### 166. Branch

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-166-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Branch  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Branch  
**Traducción:** Rama

**CONCEPTO**  
Referencia móvil a una línea de historial en Git que permite organizar trabajo y evolucionarlo de forma independiente.

**EJEMPLO PRÁCTICO**  
Crear feature/login-tests desde main.

**TECHNICAL ENGLISH**  
A movable Git reference to a line of development history.

**SIMPLE ENGLISH**  
A separate line of development in version control.

#### QA-166-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué tipo de referencia utiliza?

**ESCENARIO PRÁCTICO**  
QA trabaja sobre feature/payment-tests sin modificar directamente la línea principal.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Branch  
**Traducción:** Rama

**CONCEPTO**  
Referencia móvil a una línea de historial en Git que permite organizar trabajo y evolucionarlo de forma independiente.

**¿POR QUÉ ES CORRECTO?**  
Permite avanzar trabajo separado dentro del historial.

**TECHNICAL ENGLISH**  
A movable Git reference to a line of development history.

**SIMPLE ENGLISH**  
A separate line of development in version control.

---

### 167. Commit

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-167-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Commit  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Commit  
**Traducción:** Confirmación de cambios

**CONCEPTO**  
Registro de una instantánea del proyecto versionado, con metadatos e historial asociado.

**EJEMPLO PRÁCTICO**  
Registrar cambios con mensaje Add login tests.

**TECHNICAL ENGLISH**  
A recorded snapshot of version-controlled project content with associated metadata.

**SIMPLE ENGLISH**  
A saved snapshot of changes in version control.

#### QA-167-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué objeto crea?

**ESCENARIO PRÁCTICO**  
QA guarda una instantánea del contenido preparado con un mensaje y obtiene un identificador hash.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Commit  
**Traducción:** Confirmación de cambios

**CONCEPTO**  
Registro de una instantánea del proyecto versionado, con metadatos e historial asociado.

**¿POR QUÉ ES CORRECTO?**  
Registra una versión identificable del contenido y su relación con el historial.

**TECHNICAL ENGLISH**  
A recorded snapshot of version-controlled project content with associated metadata.

**SIMPLE ENGLISH**  
A saved snapshot of changes in version control.

---

### 168. Merge

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-168-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Merge  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Merge  
**Traducción:** Fusión

**CONCEPTO**  
Integración de líneas de desarrollo en una historia común; en Git puede crear un commit de fusión o avanzar una referencia.

**EJEMPLO PRÁCTICO**  
Integrar feature/login-tests en main.

**TECHNICAL ENGLISH**  
Combining development histories, potentially through a merge commit or fast-forward.

**SIMPLE ENGLISH**  
Combining work from different branches.

#### QA-168-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué operación se realiza?

**ESCENARIO PRÁCTICO**  
Tras aprobar un cambio, Git combina su línea de historial con la principal sin reescribir sus commits previos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Merge  
**Traducción:** Fusión

**CONCEPTO**  
Integración de líneas de desarrollo en una historia común; en Git puede crear un commit de fusión o avanzar una referencia.

**¿POR QUÉ ES CORRECTO?**  
Integra historias; no equivale a un pull request ni a un rebase.

**TECHNICAL ENGLISH**  
Combining development histories, potentially through a merge commit or fast-forward.

**SIMPLE ENGLISH**  
Combining work from different branches.

---

### 169. Pull Request

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-169-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Pull Request  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Pull Request  
**Traducción:** Solicitud de integración

**CONCEPTO**  
Propuesta en una plataforma de colaboración para revisar y eventualmente integrar cambios entre ramas.

**EJEMPLO PRÁCTICO**  
Abrir una propuesta para integrar nuevos casos en main.

**TECHNICAL ENGLISH**  
A collaboration request proposing review and integration of changes into a target branch.

**SIMPLE ENGLISH**  
A request to review and merge proposed code changes.

#### QA-169-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué artefacto de GitHub crea?

**ESCENARIO PRÁCTICO**  
QA propone cambios, adjunta resultados y solicita aprobación de compañeros antes de integrarlos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Pull Request  
**Traducción:** Solicitud de integración

**CONCEPTO**  
Propuesta en una plataforma de colaboración para revisar y eventualmente integrar cambios entre ramas.

**¿POR QUÉ ES CORRECTO?**  
Es una solicitud de revisión e integración, no la operación de fusión misma.

**TECHNICAL ENGLISH**  
A collaboration request proposing review and integration of changes into a target branch.

**SIMPLE ENGLISH**  
A request to review and merge proposed code changes.

---

### 170. Code Review

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-170-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Code Review  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Code Review  
**Traducción:** Revisión de código

**CONCEPTO**  
Evaluación del código por otras personas o mediante un proceso estructurado para encontrar problemas y mejorar calidad.

**EJEMPLO PRÁCTICO**  
Revisar nombres y manejo de errores de un script.

**TECHNICAL ENGLISH**  
Examination of code to identify issues and improve maintainability and quality.

**SIMPLE ENGLISH**  
Reviewing code to find problems and improve it.

#### QA-170-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Un compañero inspecciona un cambio de código y comenta duplicación, riesgos y legibilidad antes de integrarlo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Code Review  
**Traducción:** Revisión de código

**CONCEPTO**  
Evaluación del código por otras personas o mediante un proceso estructurado para encontrar problemas y mejorar calidad.

**¿POR QUÉ ES CORRECTO?**  
Evalúa el código, independientemente de si se usa una solicitud de integración.

**TECHNICAL ENGLISH**  
Examination of code to identify issues and improve maintainability and quality.

**SIMPLE ENGLISH**  
Reviewing code to find problems and improve it.

---

### 171. Staging Environment

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-171-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Staging Environment  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Staging Environment  
**Traducción:** Entorno de preproducción

**CONCEPTO**  
Entorno previo a producción, normalmente parecido a ella, destinado a validaciones de una versión antes de publicarla.

**EJEMPLO PRÁCTICO**  
Validar una versión con configuración similar a producción.

**TECHNICAL ENGLISH**  
A pre-production environment intended to resemble production for release validation.

**SIMPLE ENGLISH**  
An environment like production used before a release.

#### QA-171-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué entorno es?

**ESCENARIO PRÁCTICO**  
El equipo instala la versión candidata en un entorno separado que imita la configuración real para comprobaciones finales.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Staging Environment  
**Traducción:** Entorno de preproducción

**CONCEPTO**  
Entorno previo a producción, normalmente parecido a ella, destinado a validaciones de una versión antes de publicarla.

**¿POR QUÉ ES CORRECTO?**  
Es una etapa de validación previa a producción.

**TECHNICAL ENGLISH**  
A pre-production environment intended to resemble production for release validation.

**SIMPLE ENGLISH**  
An environment like production used before a release.

---

### 172. Production

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-172-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Production  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Production  
**Traducción:** Producción

**CONCEPTO**  
Entorno donde el producto está disponible para su uso operativo real.

**EJEMPLO PRÁCTICO**  
La tienda en la que compran clientes reales.

**TECHNICAL ENGLISH**  
The environment in which software is used for actual operations.

**SIMPLE ENGLISH**  
The live environment used for real work.

#### QA-172-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿En qué entorno se ejecuta?

**ESCENARIO PRÁCTICO**  
Una versión atiende pedidos de clientes reales y procesa transacciones del negocio.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Production  
**Traducción:** Producción

**CONCEPTO**  
Entorno donde el producto está disponible para su uso operativo real.

**¿POR QUÉ ES CORRECTO?**  
Es el entorno de operación real, no una simulación previa.

**TECHNICAL ENGLISH**  
The environment in which software is used for actual operations.

**SIMPLE ENGLISH**  
The live environment used for real work.

---

### 173. Deployment

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-173-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Deployment  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Deployment  
**Traducción:** Despliegue

**CONCEPTO**  
Proceso de instalar, actualizar o activar una versión en un entorno de ejecución.

**EJEMPLO PRÁCTICO**  
Instalar la nueva versión en staging.

**TECHNICAL ENGLISH**  
The process of installing or updating a software version in a target environment.

**SIMPLE ENGLISH**  
Putting a software version into an environment where it can run.

#### QA-173-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué operación ocurrió?

**ESCENARIO PRÁCTICO**  
El pipeline instala un paquete y actualiza servicios en servidores, aunque la nueva función sigue oculta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Deployment  
**Traducción:** Despliegue

**CONCEPTO**  
Proceso de instalar, actualizar o activar una versión en un entorno de ejecución.

**¿POR QUÉ ES CORRECTO?**  
Se instaló software en un entorno; no implica exponerlo a usuarios.

**TECHNICAL ENGLISH**  
The process of installing or updating a software version in a target environment.

**SIMPLE ENGLISH**  
Putting a software version into an environment where it can run.

---

### 174. Rollback

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-174-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Rollback  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Rollback  
**Traducción:** Reversión

**CONCEPTO**  
Proceso de volver a una versión o estado anterior conocido para recuperar estabilidad o deshacer un cambio.

**EJEMPLO PRÁCTICO**  
Restaurar la versión anterior tras un despliegue fallido.

**TECHNICAL ENGLISH**  
Returning to a previous known version or state after a problematic change.

**SIMPLE ENGLISH**  
Going back to an earlier version after a problem.

#### QA-174-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué acción realiza?

**ESCENARIO PRÁCTICO**  
La nueva versión provoca errores críticos; operaciones reactiva la versión anterior estable mediante el plan aprobado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Rollback  
**Traducción:** Reversión

**CONCEPTO**  
Proceso de volver a una versión o estado anterior conocido para recuperar estabilidad o deshacer un cambio.

**¿POR QUÉ ES CORRECTO?**  
Revierte un cambio para recuperar el estado previo; los datos pueden requerir tratamiento aparte.

**TECHNICAL ENGLISH**  
Returning to a previous known version or state after a problematic change.

**SIMPLE ENGLISH**  
Going back to an earlier version after a problem.

---

### 175. Hotfix

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-175-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Hotfix  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Hotfix  
**Traducción:** Corrección urgente

**CONCEPTO**  
Cambio de software preparado con prioridad para solucionar un problema urgente, normalmente en una versión operativa.

**EJEMPLO PRÁCTICO**  
Publicar un parche por un fallo de pagos.

**TECHNICAL ENGLISH**  
An urgent software change addressing a critical or time-sensitive issue.

**SIMPLE ENGLISH**  
A quick urgent fix for a serious software problem.

#### QA-175-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Cómo se llama ese tipo de corrección?

**ESCENARIO PRÁCTICO**  
Un defecto crítico de producción requiere un cambio urgente fuera del calendario habitual y una validación focalizada.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Hotfix  
**Traducción:** Corrección urgente

**CONCEPTO**  
Cambio de software preparado con prioridad para solucionar un problema urgente, normalmente en una versión operativa.

**¿POR QUÉ ES CORRECTO?**  
Su finalidad es resolver rápidamente un problema operativo urgente.

**TECHNICAL ENGLISH**  
An urgent software change addressing a critical or time-sensitive issue.

**SIMPLE ENGLISH**  
A quick urgent fix for a serious software problem.

---

### 176. Release

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-176-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Release  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Release  
**Traducción:** Lanzamiento / versión publicada

**CONCEPTO**  
Acto de poner una versión o funcionalidad a disposición de su público previsto, o la versión distribuida.

**EJEMPLO PRÁCTICO**  
Habilitar una función a clientes tras desplegarla.

**TECHNICAL ENGLISH**  
Making a software version or feature available to its intended audience, or the delivered version.

**SIMPLE ENGLISH**  
Making software available to its users.

#### QA-176-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué acción de entrega al usuario ocurrió?

**ESCENARIO PRÁCTICO**  
El código llevaba una semana instalado, pero hoy se activa para todos los usuarios mediante configuración.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Release  
**Traducción:** Lanzamiento / versión publicada

**CONCEPTO**  
Acto de poner una versión o funcionalidad a disposición de su público previsto, o la versión distribuida.

**¿POR QUÉ ES CORRECTO?**  
La funcionalidad se hizo disponible; el despliegue técnico pudo ocurrir antes.

**TECHNICAL ENGLISH**  
Making a software version or feature available to its intended audience, or the delivered version.

**SIMPLE ENGLISH**  
Making software available to its users.

---

### 177. Version Control

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-177-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Version Control  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Version Control  
**Traducción:** Control de versiones

**CONCEPTO**  
Gestión del historial de cambios de archivos para rastrear, comparar e integrar versiones.

**EJEMPLO PRÁCTICO**  
Usar Git para recuperar una versión de pruebas.

**TECHNICAL ENGLISH**  
Management of file change history to track, compare, and integrate versions.

**SIMPLE ENGLISH**  
Keeping track of changes to files over time.

#### QA-177-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué capacidad proporciona?

**ESCENARIO PRÁCTICO**  
Un sistema permite consultar quién cambió un archivo, comparar revisiones y colaborar sobre distintas líneas de trabajo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Version Control  
**Traducción:** Control de versiones

**CONCEPTO**  
Gestión del historial de cambios de archivos para rastrear, comparar e integrar versiones.

**¿POR QUÉ ES CORRECTO?**  
Gestiona cambios e historial de archivos.

**TECHNICAL ENGLISH**  
Management of file change history to track, compare, and integrate versions.

**SIMPLE ENGLISH**  
Keeping track of changes to files over time.

---

### 178. Environment Variables

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-178-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Environment Variables  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Environment Variables  
**Traducción:** Variables de entorno

**CONCEPTO**  
Pares nombre-valor suministrados al proceso por su entorno para configurar su ejecución.

**EJEMPLO PRÁCTICO**  
BASE_URL=https://example.test.

**TECHNICAL ENGLISH**  
Named values supplied through a process environment to configure execution.

**SIMPLE ENGLISH**  
Settings passed to a program through its environment.

#### QA-178-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué mecanismo de configuración usa?

**ESCENARIO PRÁCTICO**  
El mismo script lee BASE_URL y TEST_REGION del entorno sin modificar el código para cada servidor.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Environment Variables  
**Traducción:** Variables de entorno

**CONCEPTO**  
Pares nombre-valor suministrados al proceso por su entorno para configurar su ejecución.

**¿POR QUÉ ES CORRECTO?**  
Los valores se reciben del entorno del proceso.

**TECHNICAL ENGLISH**  
Named values supplied through a process environment to configure execution.

**SIMPLE ENGLISH**  
Settings passed to a program through its environment.

---

### 179. Logs

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-179-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Logs  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Logs  
**Traducción:** Registros de eventos

**CONCEPTO**  
Registros generados por sistemas o aplicaciones que documentan eventos, errores y contexto operativo.

**EJEMPLO PRÁCTICO**  
Registrar fecha, error y correlation ID.

**TECHNICAL ENGLISH**  
Records generated by systems to document events and operational context.

**SIMPLE ENGLISH**  
Records of what happened inside a system.

#### QA-179-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué evidencia consulta?

**ESCENARIO PRÁCTICO**  
Al investigar HTTP 500, QA consulta mensajes con timestamps, stack traces e identificadores de solicitud.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Logs  
**Traducción:** Registros de eventos

**CONCEPTO**  
Registros generados por sistemas o aplicaciones que documentan eventos, errores y contexto operativo.

**¿POR QUÉ ES CORRECTO?**  
Son registros de eventos ocurridos, no métricas agregadas.

**TECHNICAL ENGLISH**  
Records generated by systems to document events and operational context.

**SIMPLE ENGLISH**  
Records of what happened inside a system.

---

### 180. Monitoring

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-180-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Monitoring  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Monitoring  
**Traducción:** Monitoreo

**CONCEPTO**  
Observación sistemática de señales del sistema para conocer estado, rendimiento y posibles problemas.

**EJEMPLO PRÁCTICO**  
Seguir tasas de error y latencia en un panel.

**TECHNICAL ENGLISH**  
Systematic observation of system signals to assess health and performance.

**SIMPLE ENGLISH**  
Watching system signals to understand how it is working.

#### QA-180-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué práctica realiza?

**ESCENARIO PRÁCTICO**  
Operaciones observa constantemente disponibilidad, errores y consumo de recursos para detectar degradación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Monitoring  
**Traducción:** Monitoreo

**CONCEPTO**  
Observación sistemática de señales del sistema para conocer estado, rendimiento y posibles problemas.

**¿POR QUÉ ES CORRECTO?**  
Recolecta y observa señales de salud; no implica necesariamente notificar.

**TECHNICAL ENGLISH**  
Systematic observation of system signals to assess health and performance.

**SIMPLE ENGLISH**  
Watching system signals to understand how it is working.

---

### 181. Alerting

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-181-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Alerting  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Alerting  
**Traducción:** Generación de alertas

**CONCEPTO**  
Mecanismo que notifica cuando se cumplen condiciones que requieren atención según reglas definidas.

**EJEMPLO PRÁCTICO**  
Notificar si la tasa de error supera 5 % durante cinco minutos.

**TECHNICAL ENGLISH**  
A mechanism that sends notifications when defined conditions require attention.

**SIMPLE ENGLISH**  
Sending a notification when a system meets a warning condition.

#### QA-181-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué mecanismo opera?

**ESCENARIO PRÁCTICO**  
Una regla detecta latencia elevada sostenida y envía una notificación al equipo de guardia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Alerting  
**Traducción:** Generación de alertas

**CONCEPTO**  
Mecanismo que notifica cuando se cumplen condiciones que requieren atención según reglas definidas.

**¿POR QUÉ ES CORRECTO?**  
Convierte condiciones observadas en avisos accionables.

**TECHNICAL ENGLISH**  
A mechanism that sends notifications when defined conditions require attention.

**SIMPLE ENGLISH**  
Sending a notification when a system meets a warning condition.

---

### 182. Database

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-182-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Database  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Database  
**Traducción:** Base de datos

**CONCEPTO**  
Colección organizada de datos almacenados y gestionados para permitir acceso, modificación y consulta.

**EJEMPLO PRÁCTICO**  
Guardar usuarios y pedidos en PostgreSQL.

**TECHNICAL ENGLISH**  
An organized collection of stored data managed for retrieval and modification.

**SIMPLE ENGLISH**  
An organized place to store and access data.

#### QA-182-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué recurso inspecciona?

**ESCENARIO PRÁCTICO**  
QA verifica los registros persistidos por la aplicación en un sistema que organiza tablas y permite consultas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Database  
**Traducción:** Base de datos

**CONCEPTO**  
Colección organizada de datos almacenados y gestionados para permitir acceso, modificación y consulta.

**¿POR QUÉ ES CORRECTO?**  
Es el conjunto gestionado de datos persistidos.

**TECHNICAL ENGLISH**  
An organized collection of stored data managed for retrieval and modification.

**SIMPLE ENGLISH**  
An organized place to store and access data.

---

### 183. SQL

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-183-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** SQL  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** SQL  
**Traducción:** Lenguaje de consulta estructurado
**Nombre completo:** Structured Query Language

**CONCEPTO**  
Lenguaje utilizado para consultar, definir y manipular datos en sistemas de bases de datos relacionales y compatibles.

**EJEMPLO PRÁCTICO**  
SELECT id FROM orders WHERE status = 'PAID';.

**TECHNICAL ENGLISH**  
A language used to query, define, and manipulate data in relational and compatible database systems.

**SIMPLE ENGLISH**  
A language for working with data in relational databases.

#### QA-183-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué lenguaje emplea?

**ESCENARIO PRÁCTICO**  
QA utiliza SELECT, JOIN y WHERE para verificar pedidos registrados.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** SQL  
**Traducción:** Lenguaje de consulta estructurado
**Nombre completo:** Structured Query Language

**CONCEPTO**  
Lenguaje utilizado para consultar, definir y manipular datos en sistemas de bases de datos relacionales y compatibles.

**¿POR QUÉ ES CORRECTO?**  
Estas instrucciones son características de SQL.

**TECHNICAL ENGLISH**  
A language used to query, define, and manipulate data in relational and compatible database systems.

**SIMPLE ENGLISH**  
A language for working with data in relational databases.

---

### 184. Query

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-184-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Query  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Query  
**Traducción:** Consulta

**CONCEPTO**  
Solicitud formulada a un sistema de datos para obtener información; en algunos contextos, el término abarca otras operaciones.

**EJEMPLO PRÁCTICO**  
SELECT COUNT(*) FROM orders;.

**TECHNICAL ENGLISH**  
A request to a data system, typically to retrieve specified information.

**SIMPLE ENGLISH**  
A request for specific information from a data system.

#### QA-184-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué tipo de solicitud realiza?

**ESCENARIO PRÁCTICO**  
QA pide a la base todos los pedidos pagados de hoy usando una instrucción SELECT.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Query  
**Traducción:** Consulta

**CONCEPTO**  
Solicitud formulada a un sistema de datos para obtener información; en algunos contextos, el término abarca otras operaciones.

**¿POR QUÉ ES CORRECTO?**  
Solicita información seleccionada al sistema de datos.

**TECHNICAL ENGLISH**  
A request to a data system, typically to retrieve specified information.

**SIMPLE ENGLISH**  
A request for specific information from a data system.

---

### 185. Schema

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-185-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Schema  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Schema  
**Traducción:** Esquema de datos

**CONCEPTO**  
Definición de la estructura de datos, como tablas, columnas, tipos, relaciones y restricciones; puede ser también un espacio de nombres.

**EJEMPLO PRÁCTICO**  
Tabla users con email único y tipo texto.

**TECHNICAL ENGLISH**  
A definition of data structures and constraints, or a database namespace depending on context.

**SIMPLE ENGLISH**  
The structure that defines how data is organized.

#### QA-185-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué está examinando?

**ESCENARIO PRÁCTICO**  
QA revisa nombres de tablas, tipos, claves primarias y restricciones antes de validar persistencia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Schema  
**Traducción:** Esquema de datos

**CONCEPTO**  
Definición de la estructura de datos, como tablas, columnas, tipos, relaciones y restricciones; puede ser también un espacio de nombres.

**¿POR QUÉ ES CORRECTO?**  
Es la estructura definida de los datos; aquí no se refiere al contenido de las filas.

**TECHNICAL ENGLISH**  
A definition of data structures and constraints, or a database namespace depending on context.

**SIMPLE ENGLISH**  
The structure that defines how data is organized.

---

### 186. Migration

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-186-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Migration  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Migration  
**Traducción:** Migración de datos o esquema

**CONCEPTO**  
Cambio controlado de estructura o datos, normalmente mediante pasos versionados entre estados de una base.

**EJEMPLO PRÁCTICO**  
Agregar una columna mediante una versión de migración.

**TECHNICAL ENGLISH**  
A controlled transition of database structure or data between defined states.

**SIMPLE ENGLISH**  
A controlled change to database structure or data.

#### QA-186-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué operación realiza?

**ESCENARIO PRÁCTICO**  
Una actualización ejecuta un script versionado que crea una columna y transforma registros existentes.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Migration  
**Traducción:** Migración de datos o esquema

**CONCEPTO**  
Cambio controlado de estructura o datos, normalmente mediante pasos versionados entre estados de una base.

**¿POR QUÉ ES CORRECTO?**  
Transiciona la base entre estados definidos.

**TECHNICAL ENGLISH**  
A controlled transition of database structure or data between defined states.

**SIMPLE ENGLISH**  
A controlled change to database structure or data.

---

### 187. Cache

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-187-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Cache  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Cache  
**Traducción:** Caché

**CONCEPTO**  
Almacenamiento temporal de datos o resultados para reutilizarlos y reducir latencia o trabajo repetido.

**EJEMPLO PRÁCTICO**  
Guardar temporalmente resultados de catálogo.

**TECHNICAL ENGLISH**  
A storage mechanism retaining reusable data to reduce access time or repeated work.

**SIMPLE ENGLISH**  
Temporary storage used to make repeated access faster.

#### QA-187-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué mecanismo usa?

**ESCENARIO PRÁCTICO**  
La segunda consulta responde más rápido porque reutiliza datos almacenados durante un período, sin consultar nuevamente el origen.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Cache  
**Traducción:** Caché

**CONCEPTO**  
Almacenamiento temporal de datos o resultados para reutilizarlos y reducir latencia o trabajo repetido.

**¿POR QUÉ ES CORRECTO?**  
Reutiliza resultados; QA debe considerar expiración y datos desactualizados.

**TECHNICAL ENGLISH**  
A storage mechanism retaining reusable data to reduce access time or repeated work.

**SIMPLE ENGLISH**  
Temporary storage used to make repeated access faster.

---

### 188. Docker

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Version Control and Operations

#### QA-188-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Docker  
**Pregunta:** ¿Qué es esta herramienta y para qué se utiliza?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Docker  
**Traducción:** Docker

**CONCEPTO**  
Plataforma y conjunto de herramientas para construir imágenes y ejecutar aplicaciones en contenedores.

**EJEMPLO PRÁCTICO**  
Crear una imagen para ejecutar pruebas con dependencias iguales.

**TECHNICAL ENGLISH**  
A platform and toolset for building images and running containerized applications.

**SIMPLE ENGLISH**  
A toolset for packaging and running applications in containers.

#### QA-188-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué plataforma popularizó este ecosistema?

**ESCENARIO PRÁCTICO**  
QA utiliza una plataforma de contenedores con un motor, una CLI con subcomandos build y run, un registro público de imágenes y un formato de construcción con FROM y RUN.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Docker  
**Traducción:** Docker

**CONCEPTO**  
Plataforma y conjunto de herramientas para construir imágenes y ejecutar aplicaciones en contenedores.

**¿POR QUÉ ES CORRECTO?**  
El conjunto de construcción, registro y ejecución identifica el ecosistema Docker; existen alternativas compatibles.

**TECHNICAL ENGLISH**  
A platform and toolset for building images and running containerized applications.

**SIMPLE ENGLISH**  
A toolset for packaging and running applications in containers.

---

### 189. Container

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-189-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Container  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Container  
**Traducción:** Contenedor

**CONCEPTO**  
Instancia aislada de ejecución de una aplicación y sus dependencias, normalmente compartiendo el kernel del entorno anfitrión.

**EJEMPLO PRÁCTICO**  
Ejecutar una instancia de PostgreSQL desde una imagen.

**TECHNICAL ENGLISH**  
An isolated runtime instance packaging an application and dependencies, generally sharing its host kernel.

**SIMPLE ENGLISH**  
An isolated running package for an application and its dependencies.

#### QA-189-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué unidad de ejecución utiliza?

**ESCENARIO PRÁCTICO**  
QA inicia dos instancias aisladas de un paquete de aplicación, cada una con su configuración y procesos, sobre el mismo kernel.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Container  
**Traducción:** Contenedor

**CONCEPTO**  
Instancia aislada de ejecución de una aplicación y sus dependencias, normalmente compartiendo el kernel del entorno anfitrión.

**¿POR QUÉ ES CORRECTO?**  
Es una instancia en ejecución, no la imagen que la define ni necesariamente una VM.

**TECHNICAL ENGLISH**  
An isolated runtime instance packaging an application and dependencies, generally sharing its host kernel.

**SIMPLE ENGLISH**  
An isolated running package for an application and its dependencies.

---

### 190. Microservices

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Version Control and Operations

#### QA-190-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Microservices  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Microservices  
**Traducción:** Microservicios

**CONCEPTO**  
Estilo arquitectónico que divide un sistema en servicios relativamente pequeños, con responsabilidades delimitadas y despliegues independientes.

**EJEMPLO PRÁCTICO**  
Servicios separados de pedidos, pagos e inventario.

**TECHNICAL ENGLISH**  
An architectural style of independently deployable services with bounded responsibilities.

**SIMPLE ENGLISH**  
Small independent services that work together as a system.

#### QA-190-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué estilo aplica?

**ESCENARIO PRÁCTICO**  
Una aplicación se divide por capacidades del negocio y cada servicio puede evolucionar y desplegarse de forma independiente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Microservices  
**Traducción:** Microservicios

**CONCEPTO**  
Estilo arquitectónico que divide un sistema en servicios relativamente pequeños, con responsabilidades delimitadas y despliegues independientes.

**¿POR QUÉ ES CORRECTO?**  
La independencia de despliegue y responsabilidades distingue este estilo.

**TECHNICAL ENGLISH**  
An architectural style of independently deployable services with bounded responsibilities.

**SIMPLE ENGLISH**  
Small independent services that work together as a system.

---

### 191. Message Queue

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Version Control and Operations

#### QA-191-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Message Queue  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Message Queue  
**Traducción:** Cola de mensajes

**CONCEPTO**  
Mecanismo que almacena y entrega mensajes para desacoplar productores y consumidores, a menudo de manera asíncrona.

**EJEMPLO PRÁCTICO**  
Enviar una tarea de correo a un consumidor asíncrono.

**TECHNICAL ENGLISH**  
A messaging mechanism buffering messages between producers and consumers, often asynchronously.

**SIMPLE ENGLISH**  
A place where messages wait until another service processes them.

#### QA-191-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué mecanismo permite esa separación?

**ESCENARIO PRÁCTICO**  
El servicio de pedidos publica una tarea que queda pendiente hasta que otro servicio la procesa, sin bloquear la solicitud inicial.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Message Queue  
**Traducción:** Cola de mensajes

**CONCEPTO**  
Mecanismo que almacena y entrega mensajes para desacoplar productores y consumidores, a menudo de manera asíncrona.

**¿POR QUÉ ES CORRECTO?**  
Almacena mensajes hasta que pueden ser consumidos; las garantías de entrega dependen de la tecnología.

**TECHNICAL ENGLISH**  
A messaging mechanism buffering messages between producers and consumers, often asynchronously.

**SIMPLE ENGLISH**  
A place where messages wait until another service processes them.

---

### 192. Incident

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-192-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Incident  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Incident  
**Traducción:** Incidente

**CONCEPTO**  
Evento que interrumpe o degrada un servicio, o amenaza su operación normal, y requiere gestión o respuesta.

**EJEMPLO PRÁCTICO**  
Aumento inesperado de errores en pagos.

**TECHNICAL ENGLISH**  
An event disrupting, degrading, or threatening normal service operation and requiring response.

**SIMPLE ENGLISH**  
An event that affects normal service operation and needs attention.

#### QA-192-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué tipo de evento gestiona?

**ESCENARIO PRÁCTICO**  
Producción presenta errores intermitentes y el equipo activa el procedimiento de respuesta, aunque el servicio sigue parcialmente disponible.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Incident  
**Traducción:** Incidente

**CONCEPTO**  
Evento que interrumpe o degrada un servicio, o amenaza su operación normal, y requiere gestión o respuesta.

**¿POR QUÉ ES CORRECTO?**  
Existe una afectación operativa que requiere respuesta; no exige caída total.

**TECHNICAL ENGLISH**  
An event disrupting, degrading, or threatening normal service operation and requiring response.

**SIMPLE ENGLISH**  
An event that affects normal service operation and needs attention.

---

### 193. Outage

**Origen:** Lista original · **Prioridad:** P2 · **Módulo:** Version Control and Operations

#### QA-193-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** Outage  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Outage  
**Traducción:** Interrupción del servicio

**CONCEPTO**  
Período en que un servicio o capacidad queda indisponible para los usuarios afectados.

**EJEMPLO PRÁCTICO**  
La tienda no responde durante 20 minutos.

**TECHNICAL ENGLISH**  
A period of unavailability of a service or capability for affected users.

**SIMPLE ENGLISH**  
A period when a service is unavailable.

#### QA-193-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué tipo de indisponibilidad se registra?

**ESCENARIO PRÁCTICO**  
Ningún cliente puede acceder a la aplicación durante una caída completa del servicio.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Outage  
**Traducción:** Interrupción del servicio

**CONCEPTO**  
Período en que un servicio o capacidad queda indisponible para los usuarios afectados.

**¿POR QUÉ ES CORRECTO?**  
El servicio quedó fuera de uso; es un tipo de incidente, no todo incidente implica caída.

**TECHNICAL ENGLISH**  
A period of unavailability of a service or capability for affected users.

**SIMPLE ENGLISH**  
A period when a service is unavailable.

---

### 194. SLA

**Origen:** Lista original · **Prioridad:** P3 · **Módulo:** Version Control and Operations

#### QA-194-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Título:** SLA  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** SLA  
**Traducción:** Acuerdo de nivel de servicio
**Nombre completo:** Service Level Agreement

**CONCEPTO**  
Acuerdo entre proveedor y cliente que establece compromisos de servicio y condiciones de medición o consecuencias.

**EJEMPLO PRÁCTICO**  
Compromiso contractual de disponibilidad mensual de 99,9 %.

**TECHNICAL ENGLISH**  
An agreement defining service commitments and related measurement or consequence terms.

**SIMPLE ENGLISH**  
An agreement about the level of service a provider must deliver.

#### QA-194-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Version Control and Operations  
**Categoría:** ENGINEERING / OPERATIONS  
**Pregunta:** ¿Qué documento es?

**ESCENARIO PRÁCTICO**  
Proveedor y cliente acuerdan formalmente disponibilidad mensual, tiempos de respuesta y compensaciones por incumplimiento.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** SLA  
**Traducción:** Acuerdo de nivel de servicio
**Nombre completo:** Service Level Agreement

**CONCEPTO**  
Acuerdo entre proveedor y cliente que establece compromisos de servicio y condiciones de medición o consecuencias.

**¿POR QUÉ ES CORRECTO?**  
Es un compromiso acordado, no solo una métrica o meta interna.

**TECHNICAL ENGLISH**  
An agreement defining service commitments and related measurement or consequence terms.

**SIMPLE ENGLISH**  
An agreement about the level of service a provider must deliver.

---


## Objetivos y ejecución

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 195. Test Objective

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Testing Activities

#### QA-195-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Testing Activities  
**Categoría:** TEST ACTIVITY / CONCEPT  
**Título:** Test Objective  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Objective  
**Traducción:** Objetivo de prueba

**CONCEPTO**  
Propósito que se pretende alcanzar mediante una actividad de prueba.

**EJEMPLO PRÁCTICO**  
Evaluar el riesgo de pérdida de datos tras una actualización.

**TECHNICAL ENGLISH**  
A purpose or goal that testing is intended to achieve.

**SIMPLE ENGLISH**  
The reason why a test or testing activity is performed.

#### QA-195-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Testing Activities  
**Categoría:** TEST ACTIVITY / CONCEPT  
**Pregunta:** ¿Qué está definiendo?

**ESCENARIO PRÁCTICO**  
Antes de diseñar casos, QA establece que necesita demostrar que no se pierden pedidos al recuperar el servicio.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Objective  
**Traducción:** Objetivo de prueba

**CONCEPTO**  
Propósito que se pretende alcanzar mediante una actividad de prueba.

**¿POR QUÉ ES CORRECTO?**  
Expresa el propósito, no el procedimiento ni los criterios de aceptación.

**TECHNICAL ENGLISH**  
A purpose or goal that testing is intended to achieve.

**SIMPLE ENGLISH**  
The reason why a test or testing activity is performed.

---

### 196. Execute

**Origen:** Lista original · **Prioridad:** P1 · **Módulo:** Testing Activities

#### QA-196-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Testing Activities  
**Categoría:** TEST ACTIVITY / CONCEPT  
**Título:** Execute  
**Pregunta:** ¿Qué significa este verbo en el contexto de QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Execute  
**Traducción:** Ejecutar

**CONCEPTO**  
Verbo que significa realizar una instrucción, programa o procedimiento; en QA, llevar a cabo una prueba.

**EJEMPLO PRÁCTICO**  
Execute the login test case.

**TECHNICAL ENGLISH**  
To carry out an instruction, program, or test procedure.

**SIMPLE ENGLISH**  
To run a test or carry out an instruction.

#### QA-196-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Testing Activities  
**Categoría:** TEST ACTIVITY / CONCEPT  
**Pregunta:** ¿Qué verbo completa la instrucción?

**ESCENARIO PRÁCTICO**  
En inglés, completa la instrucción «___ the test cases and record the results» con el verbo que significa llevarlos a cabo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Execute  
**Traducción:** Ejecutar

**CONCEPTO**  
Verbo que significa realizar una instrucción, programa o procedimiento; en QA, llevar a cabo una prueba.

**¿POR QUÉ ES CORRECTO?**  
Execute es el verbo; test execution es el nombre de la actividad.

**TECHNICAL ENGLISH**  
To carry out an instruction, program, or test procedure.

**SIMPLE ENGLISH**  
To run a test or carry out an instruction.

---


## Ampliación A — Fundamentos ISTQB y principios

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 197. Static Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-197-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Static Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Static Testing  
**Traducción:** Pruebas estáticas

**CONCEPTO**  
Evaluación de productos de trabajo sin ejecutar el software objeto de prueba.

**EJEMPLO PRÁCTICO**  
Revisar requisitos o código fuente.

**TECHNICAL ENGLISH**  
Evaluation of work products without executing the software under test.

**SIMPLE ENGLISH**  
Checking work without running the software.

#### QA-197-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué tipo de prueba realiza?

**ESCENARIO PRÁCTICO**  
QA detecta contradicciones en un requisito mediante lectura y revisión, sin ejecutar la aplicación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Static Testing  
**Traducción:** Pruebas estáticas

**CONCEPTO**  
Evaluación de productos de trabajo sin ejecutar el software objeto de prueba.

**¿POR QUÉ ES CORRECTO?**  
Evalúa el producto de trabajo sin ejecutar el objeto de prueba.

**TECHNICAL ENGLISH**  
Evaluation of work products without executing the software under test.

**SIMPLE ENGLISH**  
Checking work without running the software.

---

### 198. Dynamic Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-198-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Dynamic Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Dynamic Testing  
**Traducción:** Pruebas dinámicas

**CONCEPTO**  
Evaluación que implica ejecutar el software objeto de prueba y observar su comportamiento.

**EJEMPLO PRÁCTICO**  
Ejecutar el login y observar el resultado.

**TECHNICAL ENGLISH**  
Testing that involves executing the software under test.

**SIMPLE ENGLISH**  
Checking software by running it.

#### QA-198-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué tipo de prueba aplica según si hay ejecución?

**ESCENARIO PRÁCTICO**  
QA instala una versión, introduce datos y compara las respuestas reales con las esperadas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Dynamic Testing  
**Traducción:** Pruebas dinámicas

**CONCEPTO**  
Evaluación que implica ejecutar el software objeto de prueba y observar su comportamiento.

**¿POR QUÉ ES CORRECTO?**  
El software se ejecuta para observar su comportamiento.

**TECHNICAL ENGLISH**  
Testing that involves executing the software under test.

**SIMPLE ENGLISH**  
Checking software by running it.

---

### 199. Debugging

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-199-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Debugging  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Debugging  
**Traducción:** Depuración

**CONCEPTO**  
Actividad de localizar, analizar y corregir las causas de defectos que provocan problemas en el software.

**EJEMPLO PRÁCTICO**  
Usar un depurador para investigar una excepción.

**TECHNICAL ENGLISH**  
The activity of locating, analyzing, and correcting causes of software defects.

**SIMPLE ENGLISH**  
Finding and fixing the cause of a software problem.

#### QA-199-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Después de que QA reproduce un fallo, desarrollo inspecciona variables, encuentra la condición errónea y modifica el código.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Debugging  
**Traducción:** Depuración

**CONCEPTO**  
Actividad de localizar, analizar y corregir las causas de defectos que provocan problemas en el software.

**¿POR QUÉ ES CORRECTO?**  
Busca y corrige la causa; las pruebas posteriores comprueban la solución.

**TECHNICAL ENGLISH**  
The activity of locating, analyzing, and correcting causes of software defects.

**SIMPLE ENGLISH**  
Finding and fixing the cause of a software problem.

---

### 200. Test Object

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-200-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Test Object  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Object  
**Traducción:** Objeto de prueba

**CONCEPTO**  
Producto de trabajo, componente o sistema que se somete a evaluación mediante pruebas.

**EJEMPLO PRÁCTICO**  
El módulo de pagos que se está verificando.

**TECHNICAL ENGLISH**  
The work product, component, or system being evaluated by testing.

**SIMPLE ENGLISH**  
The thing being tested.

#### QA-200-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué elemento está identificando?

**ESCENARIO PRÁCTICO**  
QA define que la aplicación de inventario, y no el sistema contable, es aquello que será evaluado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Object  
**Traducción:** Objeto de prueba

**CONCEPTO**  
Producto de trabajo, componente o sistema que se somete a evaluación mediante pruebas.

**¿POR QUÉ ES CORRECTO?**  
Es aquello sobre lo que se realizan las pruebas.

**TECHNICAL ENGLISH**  
The work product, component, or system being evaluated by testing.

**SIMPLE ENGLISH**  
The thing being tested.

---

### 201. Test Basis

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-201-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Test Basis  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Basis  
**Traducción:** Base de pruebas

**CONCEPTO**  
Información utilizada para analizar qué probar y diseñar las pruebas.

**EJEMPLO PRÁCTICO**  
Requisitos, historias y diagramas de estados.

**TECHNICAL ENGLISH**  
Information used as a basis for test analysis and design.

**SIMPLE ENGLISH**  
Information that helps testers decide what to test.

#### QA-201-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué papel cumple esa especificación?

**ESCENARIO PRÁCTICO**  
QA usa la especificación de descuentos para identificar condiciones y diseñar casos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Basis  
**Traducción:** Base de pruebas

**CONCEPTO**  
Información utilizada para analizar qué probar y diseñar las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Proporciona la información de la que se derivan las pruebas.

**TECHNICAL ENGLISH**  
Information used as a basis for test analysis and design.

**SIMPLE ENGLISH**  
Information that helps testers decide what to test.

---

### 202. Testware

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-202-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Testware  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Testware  
**Traducción:** Productos de trabajo de prueba

**CONCEPTO**  
Artefactos producidos o utilizados para apoyar actividades de prueba, como casos, datos, scripts y resultados.

**EJEMPLO PRÁCTICO**  
Casos, datos y scripts de automatización.

**TECHNICAL ENGLISH**  
Work products produced or used to support testing activities.

**SIMPLE ENGLISH**  
The documents, data, scripts, and other items used for testing.

#### QA-202-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué término colectivo los agrupa?

**ESCENARIO PRÁCTICO**  
Al cerrar el proyecto, QA conserva planes, casos, datos, scripts y reportes para reutilizarlos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Testware  
**Traducción:** Productos de trabajo de prueba

**CONCEPTO**  
Artefactos producidos o utilizados para apoyar actividades de prueba, como casos, datos, scripts y resultados.

**¿POR QUÉ ES CORRECTO?**  
Son los productos de trabajo de prueba, no el software evaluado.

**TECHNICAL ENGLISH**  
Work products produced or used to support testing activities.

**SIMPLE ENGLISH**  
The documents, data, scripts, and other items used for testing.

---

### 203. Testing Shows The Presence Of Defects

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-203-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Testing Shows The Presence Of Defects  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Testing Shows The Presence Of Defects  
**Traducción:** Las pruebas muestran presencia de defectos

**CONCEPTO**  
Principio según el cual las pruebas pueden revelar defectos, pero no demostrar que un producto está libre de ellos.

**EJEMPLO PRÁCTICO**  
Una suite pasa, pero luego aparece un fallo no cubierto.

**TECHNICAL ENGLISH**  
The principle that testing can reveal defects but cannot prove their absence.

**SIMPLE ENGLISH**  
Tests can find defects but cannot prove there are none.

#### QA-203-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio contradice su conclusión?

**ESCENARIO PRÁCTICO**  
Todas las pruebas pasan y un gerente afirma que eso demuestra que no existe ningún defecto.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Testing Shows The Presence Of Defects  
**Traducción:** Las pruebas muestran presencia de defectos

**CONCEPTO**  
Principio según el cual las pruebas pueden revelar defectos, pero no demostrar que un producto está libre de ellos.

**¿POR QUÉ ES CORRECTO?**  
La ausencia de fallos observados no garantiza ausencia de defectos.

**TECHNICAL ENGLISH**  
The principle that testing can reveal defects but cannot prove their absence.

**SIMPLE ENGLISH**  
Tests can find defects but cannot prove there are none.

---

### 204. Exhaustive Testing Is Impossible

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-204-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Exhaustive Testing Is Impossible  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Exhaustive Testing Is Impossible  
**Traducción:** Las pruebas exhaustivas son imposibles

**CONCEPTO**  
Principio que reconoce que probar todas las combinaciones posibles suele ser inviable salvo casos triviales.

**EJEMPLO PRÁCTICO**  
Seleccionar valores representativos de un formulario enorme.

**TECHNICAL ENGLISH**  
The principle that testing every possible combination is impractical except in trivial cases.

**SIMPLE ENGLISH**  
You usually cannot test every possible combination.

#### QA-204-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio justifica esa decisión?

**ESCENARIO PRÁCTICO**  
QA calcula millones de combinaciones posibles y debe usar técnicas y riesgos para seleccionar casos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Exhaustive Testing Is Impossible  
**Traducción:** Las pruebas exhaustivas son imposibles

**CONCEPTO**  
Principio que reconoce que probar todas las combinaciones posibles suele ser inviable salvo casos triviales.

**¿POR QUÉ ES CORRECTO?**  
La cantidad de combinaciones hace inviable probarlas todas.

**TECHNICAL ENGLISH**  
The principle that testing every possible combination is impractical except in trivial cases.

**SIMPLE ENGLISH**  
You usually cannot test every possible combination.

---

### 205. Early Testing Saves Time And Money

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-205-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Early Testing Saves Time And Money  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Early Testing Saves Time And Money  
**Traducción:** Las pruebas tempranas ahorran tiempo y dinero

**CONCEPTO**  
Principio según el cual detectar problemas temprano reduce normalmente retrabajo y costo de corrección.

**EJEMPLO PRÁCTICO**  
Detectar una regla ambigua antes de codificar.

**TECHNICAL ENGLISH**  
The principle that early testing can reduce later rework and cost.

**SIMPLE ENGLISH**  
Finding problems early can save time and money.

#### QA-205-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio ilustra?

**ESCENARIO PRÁCTICO**  
Un requisito contradictorio se corrige durante una revisión y se evita reescribir código, casos y documentación más adelante.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Early Testing Saves Time And Money  
**Traducción:** Las pruebas tempranas ahorran tiempo y dinero

**CONCEPTO**  
Principio según el cual detectar problemas temprano reduce normalmente retrabajo y costo de corrección.

**¿POR QUÉ ES CORRECTO?**  
La detección temprana reduce el retrabajo posterior.

**TECHNICAL ENGLISH**  
The principle that early testing can reduce later rework and cost.

**SIMPLE ENGLISH**  
Finding problems early can save time and money.

---

### 206. Tests Wear Out

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-206-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Tests Wear Out  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Tests Wear Out  
**Traducción:** Las pruebas se desgastan

**CONCEPTO**  
Principio según el cual repetir las mismas pruebas sin adaptarlas tiende a reducir su capacidad de descubrir defectos nuevos.

**EJEMPLO PRÁCTICO**  
Actualizar datos y casos de una suite antigua.

**TECHNICAL ENGLISH**  
The principle that unchanged repeated tests tend to find fewer new defects over time.

**SIMPLE ENGLISH**  
Repeating the same tests may find fewer new problems over time.

#### QA-206-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio motiva esa renovación?

**ESCENARIO PRÁCTICO**  
Una suite lleva meses sin descubrir problemas nuevos; QA renueva datos y añade casos para riesgos recientes.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Tests Wear Out  
**Traducción:** Las pruebas se desgastan

**CONCEPTO**  
Principio según el cual repetir las mismas pruebas sin adaptarlas tiende a reducir su capacidad de descubrir defectos nuevos.

**¿POR QUÉ ES CORRECTO?**  
Las pruebas sin cambios pierden capacidad de revelar defectos nuevos, aunque sigan siendo útiles para regresión.

**TECHNICAL ENGLISH**  
The principle that unchanged repeated tests tend to find fewer new defects over time.

**SIMPLE ENGLISH**  
Repeating the same tests may find fewer new problems over time.

---

### 207. Testing Is Context Dependent

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-207-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Testing Is Context Dependent  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Testing Is Context Dependent  
**Traducción:** Las pruebas dependen del contexto

**CONCEPTO**  
Principio según el cual el enfoque de pruebas debe adaptarse al producto, riesgos, restricciones y entorno.

**EJEMPLO PRÁCTICO**  
Probar un juego y un sistema médico de manera diferente.

**TECHNICAL ENGLISH**  
The principle that appropriate testing depends on the product and its context.

**SIMPLE ENGLISH**  
Different products and situations need different testing approaches.

#### QA-207-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio explica la diferencia?

**ESCENARIO PRÁCTICO**  
El equipo no aplica el mismo enfoque a un prototipo de juego y a un sistema de seguridad industrial.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Testing Is Context Dependent  
**Traducción:** Las pruebas dependen del contexto

**CONCEPTO**  
Principio según el cual el enfoque de pruebas debe adaptarse al producto, riesgos, restricciones y entorno.

**¿POR QUÉ ES CORRECTO?**  
El enfoque se adapta al contexto y al nivel de riesgo.

**TECHNICAL ENGLISH**  
The principle that appropriate testing depends on the product and its context.

**SIMPLE ENGLISH**  
Different products and situations need different testing approaches.

---

### 208. Absence-of-defects Fallacy

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** QA Fundamentals

#### QA-208-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Título:** Absence-of-defects Fallacy  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Absence-of-defects Fallacy  
**Traducción:** Falacia de ausencia de defectos

**CONCEPTO**  
Principio que advierte que un producto sin defectos conocidos puede fracasar si no satisface las necesidades reales.

**EJEMPLO PRÁCTICO**  
Una app cumple requisitos pero no resuelve el problema del usuario.

**TECHNICAL ENGLISH**  
The principle that even software with few known defects may fail to meet user needs.

**SIMPLE ENGLISH**  
Software can pass its tests and still be the wrong product.

#### QA-208-B · Aplicación práctica

**ANVERSO**

**Encabezado:** QA Fundamentals  
**Categoría:** TEST CONCEPT / PRINCIPLE  
**Pregunta:** ¿Qué principio ilustra?

**ESCENARIO PRÁCTICO**  
Una herramienta cumple la especificación y no presenta fallos conocidos, pero los usuarios no pueden realizar su tarea real con ella.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Absence-of-defects Fallacy  
**Traducción:** Falacia de ausencia de defectos

**CONCEPTO**  
Principio que advierte que un producto sin defectos conocidos puede fracasar si no satisface las necesidades reales.

**¿POR QUÉ ES CORRECTO?**  
La calidad funcional respecto a requisitos no garantiza utilidad ni éxito del producto.

**TECHNICAL ENGLISH**  
The principle that even software with few known defects may fail to meet user needs.

**SIMPLE ENGLISH**  
Software can pass its tests and still be the wrong product.

---


## Ampliación B — Actividades, gestión y revisión

**Consulta técnica del módulo:** [ISTQB CTFL v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) · [ISTQB Glossary](https://glossary.istqb.org/)

### 209. Test Planning

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-209-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Planning  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Planning  
**Traducción:** Planificación de pruebas

**CONCEPTO**  
Actividad de definir objetivos y seleccionar un enfoque adecuado para alcanzarlos con los recursos y restricciones disponibles.

**EJEMPLO PRÁCTICO**  
Determinar alcance, calendario y responsabilidades.

**TECHNICAL ENGLISH**  
Defining testing objectives and selecting an approach to achieve them within constraints.

**SIMPLE ENGLISH**  
Deciding what testing will achieve and how to organize it.

#### QA-209-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza, no el documento que produce?

**ESCENARIO PRÁCTICO**  
QA define objetivos, recursos y estrategia para una entrega antes de iniciar el trabajo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Planning  
**Traducción:** Planificación de pruebas

**CONCEPTO**  
Actividad de definir objetivos y seleccionar un enfoque adecuado para alcanzarlos con los recursos y restricciones disponibles.

**¿POR QUÉ ES CORRECTO?**  
Organiza y dirige el trabajo de prueba a partir de objetivos y restricciones.

**TECHNICAL ENGLISH**  
Defining testing objectives and selecting an approach to achieve them within constraints.

**SIMPLE ENGLISH**  
Deciding what testing will achieve and how to organize it.

---

### 210. Test Analysis

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-210-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Analysis  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Analysis  
**Traducción:** Análisis de pruebas

**CONCEPTO**  
Actividad de estudiar la base de pruebas e identificar y priorizar condiciones que deben evaluarse.

**EJEMPLO PRÁCTICO**  
Identificar reglas verificables de una historia.

**TECHNICAL ENGLISH**  
Analyzing the test basis to identify and prioritize test conditions.

**SIMPLE ENGLISH**  
Studying information to decide what needs to be tested.

#### QA-210-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
QA lee requisitos y obtiene una lista de condiciones de prueba sin seleccionar todavía valores específicos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Analysis  
**Traducción:** Análisis de pruebas

**CONCEPTO**  
Actividad de estudiar la base de pruebas e identificar y priorizar condiciones que deben evaluarse.

**¿POR QUÉ ES CORRECTO?**  
Responde qué probar; el diseño concreta cómo comprobarlo.

**TECHNICAL ENGLISH**  
Analyzing the test basis to identify and prioritize test conditions.

**SIMPLE ENGLISH**  
Studying information to decide what needs to be tested.

---

### 211. Test Implementation

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-211-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Implementation  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Implementation  
**Traducción:** Implementación de pruebas

**CONCEPTO**  
Actividad de crear y preparar los artefactos, datos, procedimientos y entorno necesarios para ejecutar las pruebas.

**EJEMPLO PRÁCTICO**  
Configurar datos, scripts y orden de ejecución.

**TECHNICAL ENGLISH**  
Preparing and organizing testware, test data, procedures, and environments for execution.

**SIMPLE ENGLISH**  
Getting tests, data, and the environment ready to run.

#### QA-211-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Con casos ya diseñados, QA crea scripts, carga datos y organiza suites ejecutables.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Implementation  
**Traducción:** Implementación de pruebas

**CONCEPTO**  
Actividad de crear y preparar los artefactos, datos, procedimientos y entorno necesarios para ejecutar las pruebas.

**¿POR QUÉ ES CORRECTO?**  
Prepara las pruebas para que puedan ejecutarse.

**TECHNICAL ENGLISH**  
Preparing and organizing testware, test data, procedures, and environments for execution.

**SIMPLE ENGLISH**  
Getting tests, data, and the environment ready to run.

---

### 212. Test Execution

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-212-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Execution  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Execution  
**Traducción:** Ejecución de pruebas

**CONCEPTO**  
Actividad de llevar a cabo pruebas, comparar resultados reales y esperados y registrar hallazgos.

**EJEMPLO PRÁCTICO**  
Ejecutar TC-05 y registrar Pass o Fail.

**TECHNICAL ENGLISH**  
Running tests, comparing observed and expected results, and recording findings.

**SIMPLE ENGLISH**  
Running tests and checking and recording their results.

#### QA-212-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad del proceso realiza?

**ESCENARIO PRÁCTICO**  
QA corre los casos planificados, compara las respuestas y documenta discrepancias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Execution  
**Traducción:** Ejecución de pruebas

**CONCEPTO**  
Actividad de llevar a cabo pruebas, comparar resultados reales y esperados y registrar hallazgos.

**¿POR QUÉ ES CORRECTO?**  
Es la actividad de ejecutar y evaluar, no solo una instancia de ejecución.

**TECHNICAL ENGLISH**  
Running tests, comparing observed and expected results, and recording findings.

**SIMPLE ENGLISH**  
Running tests and checking and recording their results.

---

### 213. Test Monitoring

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-213-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Monitoring  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Monitoring  
**Traducción:** Seguimiento de pruebas

**CONCEPTO**  
Actividad de observar el progreso y los resultados de prueba para compararlos con el plan.

**EJEMPLO PRÁCTICO**  
Medir cobertura y avance diario.

**TECHNICAL ENGLISH**  
Tracking testing progress and results against the plan.

**SIMPLE ENGLISH**  
Checking whether testing is progressing as planned.

#### QA-213-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
QA compara diariamente casos ejecutados, defectos y cobertura con los objetivos del plan.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Monitoring  
**Traducción:** Seguimiento de pruebas

**CONCEPTO**  
Actividad de observar el progreso y los resultados de prueba para compararlos con el plan.

**¿POR QUÉ ES CORRECTO?**  
Observa y compara el avance; todavía no supone tomar acciones correctivas.

**TECHNICAL ENGLISH**  
Tracking testing progress and results against the plan.

**SIMPLE ENGLISH**  
Checking whether testing is progressing as planned.

---

### 214. Test Control

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-214-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Control  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Control  
**Traducción:** Control de pruebas

**CONCEPTO**  
Actividad de tomar acciones para ajustar el trabajo de prueba y acercarlo a los objetivos cuando es necesario.

**EJEMPLO PRÁCTICO**  
Reasignar testers por retrasos de una suite crítica.

**TECHNICAL ENGLISH**  
Taking corrective actions to steer testing toward its objectives.

**SIMPLE ENGLISH**  
Adjusting testing when progress does not match the plan.

#### QA-214-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad aplica?

**ESCENARIO PRÁCTICO**  
Al detectar retrasos, el responsable cambia prioridades y asigna recursos para cumplir objetivos críticos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Control  
**Traducción:** Control de pruebas

**CONCEPTO**  
Actividad de tomar acciones para ajustar el trabajo de prueba y acercarlo a los objetivos cuando es necesario.

**¿POR QUÉ ES CORRECTO?**  
Actúa sobre las desviaciones detectadas mediante el seguimiento.

**TECHNICAL ENGLISH**  
Taking corrective actions to steer testing toward its objectives.

**SIMPLE ENGLISH**  
Adjusting testing when progress does not match the plan.

---

### 215. Test Completion

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-215-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Completion  
**Pregunta:** ¿En qué consiste esta actividad?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Completion  
**Traducción:** Cierre de pruebas

**CONCEPTO**  
Actividad de consolidar resultados, documentar asuntos pendientes, preservar artefactos y extraer aprendizajes al alcanzar un hito.

**EJEMPLO PRÁCTICO**  
Emitir informe final y archivar casos reutilizables.

**TECHNICAL ENGLISH**  
Consolidating test outcomes, preserving testware, and capturing lessons at a testing milestone.

**SIMPLE ENGLISH**  
Wrapping up testing and recording results and lessons.

#### QA-215-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Al finalizar una entrega, QA resume resultados, riesgos pendientes y aprendizajes, y conserva los casos útiles.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Completion  
**Traducción:** Cierre de pruebas

**CONCEPTO**  
Actividad de consolidar resultados, documentar asuntos pendientes, preservar artefactos y extraer aprendizajes al alcanzar un hito.

**¿POR QUÉ ES CORRECTO?**  
Cierra el trabajo de prueba del hito y deja información para futuras actividades.

**TECHNICAL ENGLISH**  
Consolidating test outcomes, preserving testware, and capturing lessons at a testing milestone.

**SIMPLE ENGLISH**  
Wrapping up testing and recording results and lessons.

---

### 216. Entry Criteria

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-216-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Entry Criteria  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Entry Criteria  
**Traducción:** Criterios de entrada

**CONCEPTO**  
Condiciones que deberían cumplirse para comenzar una actividad de prueba según el plan.

**EJEMPLO PRÁCTICO**  
Build disponible y entorno configurado.

**TECHNICAL ENGLISH**  
Conditions expected to be satisfied before starting a testing activity.

**SIMPLE ENGLISH**  
Conditions that should be met before testing starts.

#### QA-216-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de criterios aplica?

**ESCENARIO PRÁCTICO**  
Antes de iniciar regresión, el equipo exige una versión instalable, datos preparados y funciones básicas operativas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Entry Criteria  
**Traducción:** Criterios de entrada

**CONCEPTO**  
Condiciones que deberían cumplirse para comenzar una actividad de prueba según el plan.

**¿POR QUÉ ES CORRECTO?**  
Determinan la preparación para comenzar una actividad.

**TECHNICAL ENGLISH**  
Conditions expected to be satisfied before starting a testing activity.

**SIMPLE ENGLISH**  
Conditions that should be met before testing starts.

---

### 217. Exit Criteria

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-217-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Exit Criteria  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Exit Criteria  
**Traducción:** Criterios de salida

**CONCEPTO**  
Condiciones acordadas que permiten considerar completada una actividad de prueba o decidir su finalización.

**EJEMPLO PRÁCTICO**  
Cobertura crítica completada y ningún defecto bloqueante abierto.

**TECHNICAL ENGLISH**  
Agreed conditions used to determine whether a testing activity can be considered complete.

**SIMPLE ENGLISH**  
Conditions that help decide when testing can finish.

#### QA-217-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué criterios usa?

**ESCENARIO PRÁCTICO**  
El plan establece que para cerrar la ronda deben ejecutarse casos críticos y evaluarse los riesgos residuales.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Exit Criteria  
**Traducción:** Criterios de salida

**CONCEPTO**  
Condiciones acordadas que permiten considerar completada una actividad de prueba o decidir su finalización.

**¿POR QUÉ ES CORRECTO?**  
Definen cuándo puede darse por terminada la actividad, no garantizan calidad absoluta.

**TECHNICAL ENGLISH**  
Agreed conditions used to determine whether a testing activity can be considered complete.

**SIMPLE ENGLISH**  
Conditions that help decide when testing can finish.

---

### 218. Review

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-218-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Review  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Review  
**Traducción:** Revisión

**CONCEPTO**  
Evaluación estática de un producto de trabajo, generalmente realizada por personas para encontrar problemas y mejorar su calidad.

**EJEMPLO PRÁCTICO**  
Revisar requisitos antes de programar.

**TECHNICAL ENGLISH**  
A static evaluation of a work product, typically involving people.

**SIMPLE ENGLISH**  
Examining a work product to find issues and improve it.

#### QA-218-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad estática realizan?

**ESCENARIO PRÁCTICO**  
Dos compañeros leen un documento de diseño y registran ambigüedades y contradicciones.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Review  
**Traducción:** Revisión

**CONCEPTO**  
Evaluación estática de un producto de trabajo, generalmente realizada por personas para encontrar problemas y mejorar su calidad.

**¿POR QUÉ ES CORRECTO?**  
Inspeccionan un producto de trabajo sin ejecutarlo.

**TECHNICAL ENGLISH**  
A static evaluation of a work product, typically involving people.

**SIMPLE ENGLISH**  
Examining a work product to find issues and improve it.

---

### 219. Static Analysis

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-219-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Static Analysis  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Static Analysis  
**Traducción:** Análisis estático

**CONCEPTO**  
Evaluación de un producto de trabajo sin ejecutarlo, normalmente mediante herramientas que analizan su estructura o reglas.

**EJEMPLO PRÁCTICO**  
Detectar variables no utilizadas con un analizador.

**TECHNICAL ENGLISH**  
Tool-supported examination of a work product without executing it.

**SIMPLE ENGLISH**  
Using a tool to check code or other work without running it.

#### QA-219-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué actividad realiza?

**ESCENARIO PRÁCTICO**  
Una herramienta examina el código fuente y detecta posibles rutas incorrectas sin iniciar la aplicación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Static Analysis  
**Traducción:** Análisis estático

**CONCEPTO**  
Evaluación de un producto de trabajo sin ejecutarlo, normalmente mediante herramientas que analizan su estructura o reglas.

**¿POR QUÉ ES CORRECTO?**  
Analiza propiedades del código sin ejecutar el software evaluado.

**TECHNICAL ENGLISH**  
Tool-supported examination of a work product without executing it.

**SIMPLE ENGLISH**  
Using a tool to check code or other work without running it.

---

### 220. Confirmation Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-220-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Confirmation Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Confirmation Testing  
**Traducción:** Pruebas de confirmación

**CONCEPTO**  
Pruebas dirigidas a verificar que un defecto previamente identificado fue corregido.

**EJEMPLO PRÁCTICO**  
Repetir el caso que producía un error de redondeo.

**TECHNICAL ENGLISH**  
Testing performed to establish whether a previously identified defect has been corrected.

**SIMPLE ENGLISH**  
Testing again to confirm that a specific defect is fixed.

#### QA-220-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de prueba realiza?

**ESCENARIO PRÁCTICO**  
En la terminología formal de ISTQB, QA repite el caso que evidenció un defecto después de aplicar su corrección.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Confirmation Testing  
**Traducción:** Pruebas de confirmación

**CONCEPTO**  
Pruebas dirigidas a verificar que un defecto previamente identificado fue corregido.

**¿POR QUÉ ES CORRECTO?**  
Confirma la corrección concreta; retesting es un sinónimo habitual.

**TECHNICAL ENGLISH**  
Testing performed to establish whether a previously identified defect has been corrected.

**SIMPLE ENGLISH**  
Testing again to confirm that a specific defect is fixed.

---

### 221. Component Integration Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-221-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Component Integration Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Component Integration Testing  
**Traducción:** Pruebas de integración de componentes

**CONCEPTO**  
Nivel que evalúa interfaces e interacciones entre componentes dentro de un sistema.

**EJEMPLO PRÁCTICO**  
Integrar módulo de carrito y módulo de descuentos de una app.

**TECHNICAL ENGLISH**  
Testing interfaces and interactions between components within a system.

**SIMPLE ENGLISH**  
Checking how components inside one system work together.

#### QA-221-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué nivel específico es?

**ESCENARIO PRÁCTICO**  
En una aplicación monolítica, QA comprueba la comunicación entre dos módulos internos ya probados individualmente.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Component Integration Testing  
**Traducción:** Pruebas de integración de componentes

**CONCEPTO**  
Nivel que evalúa interfaces e interacciones entre componentes dentro de un sistema.

**¿POR QUÉ ES CORRECTO?**  
Evalúa integración entre componentes del mismo sistema.

**TECHNICAL ENGLISH**  
Testing interfaces and interactions between components within a system.

**SIMPLE ENGLISH**  
Checking how components inside one system work together.

---

### 222. System Integration Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-222-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** System Integration Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** System Integration Testing  
**Traducción:** Pruebas de integración de sistemas

**CONCEPTO**  
Nivel que evalúa interfaces e interacciones entre el sistema y otros sistemas o servicios externos.

**EJEMPLO PRÁCTICO**  
Verificar la integración con una pasarela de pagos externa.

**TECHNICAL ENGLISH**  
Testing interfaces and interactions between a system and other systems or external services.

**SIMPLE ENGLISH**  
Checking how separate systems communicate and work together.

#### QA-222-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué nivel específico aplica?

**ESCENARIO PRÁCTICO**  
QA comprueba el intercambio de mensajes entre el sistema de pedidos y un proveedor externo de facturación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** System Integration Testing  
**Traducción:** Pruebas de integración de sistemas

**CONCEPTO**  
Nivel que evalúa interfaces e interacciones entre el sistema y otros sistemas o servicios externos.

**¿POR QUÉ ES CORRECTO?**  
La interfaz cruza límites de sistemas independientes.

**TECHNICAL ENGLISH**  
Testing interfaces and interactions between a system and other systems or external services.

**SIMPLE ENGLISH**  
Checking how separate systems communicate and work together.

---

### 223. Maintenance Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-223-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Maintenance Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Maintenance Testing  
**Traducción:** Pruebas de mantenimiento

**CONCEPTO**  
Pruebas realizadas sobre un sistema existente que ya está en operación ante cambios, migraciones o retirada, considerando sus riesgos.

**EJEMPLO PRÁCTICO**  
Evaluar una actualización de base de datos en una aplicación existente.

**TECHNICAL ENGLISH**  
Testing an existing operational system in response to changes, migration, or retirement.

**SIMPLE ENGLISH**  
Testing an existing system after or around maintenance changes.

#### QA-223-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué categoría de pruebas realiza?

**ESCENARIO PRÁCTICO**  
Una aplicación ya operativa migra a una versión nueva de su plataforma; QA comprueba los impactos del cambio y el mantenimiento de datos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Maintenance Testing  
**Traducción:** Pruebas de mantenimiento

**CONCEPTO**  
Pruebas realizadas sobre un sistema existente que ya está en operación ante cambios, migraciones o retirada, considerando sus riesgos.

**¿POR QUÉ ES CORRECTO?**  
El contexto es el mantenimiento de un sistema existente.

**TECHNICAL ENGLISH**  
Testing an existing operational system in response to changes, migration, or retirement.

**SIMPLE ENGLISH**  
Testing an existing system after or around maintenance changes.

---

### 224. Product Risk

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-224-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Product Risk  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Product Risk  
**Traducción:** Riesgo de producto

**CONCEPTO**  
Riesgo relacionado con posibles problemas de calidad del producto y su impacto para usuarios o negocio.

**EJEMPLO PRÁCTICO**  
Posible pérdida de datos de clientes.

**TECHNICAL ENGLISH**  
A risk related to potential product quality problems and their consequences.

**SIMPLE ENGLISH**  
The risk that a product may fail or cause harm.

#### QA-224-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de riesgo evalúa?

**ESCENARIO PRÁCTICO**  
El equipo considera la posibilidad de que el sistema calcule impuestos incorrectamente y sus consecuencias.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Product Risk  
**Traducción:** Riesgo de producto

**CONCEPTO**  
Riesgo relacionado con posibles problemas de calidad del producto y su impacto para usuarios o negocio.

**¿POR QUÉ ES CORRECTO?**  
Afecta la calidad o comportamiento del producto.

**TECHNICAL ENGLISH**  
A risk related to potential product quality problems and their consequences.

**SIMPLE ENGLISH**  
The risk that a product may fail or cause harm.

---

### 225. Project Risk

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-225-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Project Risk  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Project Risk  
**Traducción:** Riesgo de proyecto

**CONCEPTO**  
Riesgo que amenaza objetivos del proyecto, como plazos, presupuesto, recursos o capacidad de entrega.

**EJEMPLO PRÁCTICO**  
No disponer de un entorno a tiempo.

**TECHNICAL ENGLISH**  
A risk threatening project objectives such as schedule, resources, or delivery.

**SIMPLE ENGLISH**  
A risk that may stop a project from meeting its goals.

#### QA-225-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de riesgo es?

**ESCENARIO PRÁCTICO**  
El proveedor no entregará a tiempo el entorno de pruebas y podría retrasar la entrega.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Project Risk  
**Traducción:** Riesgo de proyecto

**CONCEPTO**  
Riesgo que amenaza objetivos del proyecto, como plazos, presupuesto, recursos o capacidad de entrega.

**¿POR QUÉ ES CORRECTO?**  
Amenaza el logro del proyecto; no describe directamente un defecto del producto.

**TECHNICAL ENGLISH**  
A risk threatening project objectives such as schedule, resources, or delivery.

**SIMPLE ENGLISH**  
A risk that may stop a project from meeting its goals.

---

### 226. Precondition

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-226-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Precondition  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Precondition  
**Traducción:** Precondición

**CONCEPTO**  
Estado o condición que debe existir antes de ejecutar un caso de prueba o una acción.

**EJEMPLO PRÁCTICO**  
El usuario debe tener una cuenta activa antes de probar su cambio de contraseña.

**TECHNICAL ENGLISH**  
A condition or state that must hold before a test or action begins.

**SIMPLE ENGLISH**  
Something that must be true before a test starts.

#### QA-226-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué campo contiene esas condiciones?

**ESCENARIO PRÁCTICO**  
Un caso indica que deben existir un pedido pagado y una sesión iniciada antes del primer paso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Precondition  
**Traducción:** Precondición

**CONCEPTO**  
Estado o condición que debe existir antes de ejecutar un caso de prueba o una acción.

**¿POR QUÉ ES CORRECTO?**  
Establece el estado inicial requerido para ejecutar el caso.

**TECHNICAL ENGLISH**  
A condition or state that must hold before a test or action begins.

**SIMPLE ENGLISH**  
Something that must be true before a test starts.

---

### 227. Postcondition

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-227-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Postcondition  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Postcondition  
**Traducción:** Poscondición

**CONCEPTO**  
Estado que se espera que exista al finalizar una prueba o acción, incluida la limpieza requerida cuando se especifica.

**EJEMPLO PRÁCTICO**  
La cuenta de prueba debe quedar eliminada al terminar.

**TECHNICAL ENGLISH**  
A condition expected to hold after a test or action has completed.

**SIMPLE ENGLISH**  
Something expected to be true after a test finishes.

#### QA-227-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de condición describe?

**ESCENARIO PRÁCTICO**  
El caso de devolución establece que al finalizar el pedido debe quedar en estado reembolsado y los datos temporales eliminados.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Postcondition  
**Traducción:** Poscondición

**CONCEPTO**  
Estado que se espera que exista al finalizar una prueba o acción, incluida la limpieza requerida cuando se especifica.

**¿POR QUÉ ES CORRECTO?**  
Se refiere al estado posterior a la ejecución.

**TECHNICAL ENGLISH**  
A condition expected to hold after a test or action has completed.

**SIMPLE ENGLISH**  
Something expected to be true after a test finishes.

---

### 228. Test Evidence

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-228-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Test Evidence  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Test Evidence  
**Traducción:** Evidencia de prueba

**CONCEPTO**  
Información registrada que respalda resultados, observaciones o defectos de una actividad de prueba.

**EJEMPLO PRÁCTICO**  
Captura, video o registro de una respuesta de API.

**TECHNICAL ENGLISH**  
Recorded information supporting test outcomes, observations, or reported issues.

**SIMPLE ENGLISH**  
Information that supports what happened during a test.

#### QA-228-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de información recopila?

**ESCENARIO PRÁCTICO**  
QA adjunta un video y los logs correspondientes para demostrar lo ocurrido durante un caso.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Test Evidence  
**Traducción:** Evidencia de prueba

**CONCEPTO**  
Información registrada que respalda resultados, observaciones o defectos de una actividad de prueba.

**¿POR QUÉ ES CORRECTO?**  
Respalda una observación y facilita investigación y verificación.

**TECHNICAL ENGLISH**  
Recorded information supporting test outcomes, observations, or reported issues.

**SIMPLE ENGLISH**  
Information that supports what happened during a test.

---

### 229. Blocked Test

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-229-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** Blocked Test  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Blocked Test  
**Traducción:** Prueba bloqueada

**CONCEPTO**  
Caso que no puede ejecutarse o completarse debido a una condición externa o dependencia que lo impide.

**EJEMPLO PRÁCTICO**  
No se puede probar pago porque el entorno está caído.

**TECHNICAL ENGLISH**  
A test that cannot be executed or completed because a blocking condition prevents it.

**SIMPLE ENGLISH**  
A test that cannot be run or finished because something is blocking it.

#### QA-229-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué estado corresponde al caso, según la convención del equipo?

**ESCENARIO PRÁCTICO**  
El entorno de autenticación no está disponible y QA no logra alcanzar la pantalla que debe probar.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Blocked Test  
**Traducción:** Prueba bloqueada

**CONCEPTO**  
Caso que no puede ejecutarse o completarse debido a una condición externa o dependencia que lo impide.

**¿POR QUÉ ES CORRECTO?**  
No se pudo completar la comprobación; no hay evidencia suficiente para marcar su objetivo como fallido.

**TECHNICAL ENGLISH**  
A test that cannot be executed or completed because a blocking condition prevents it.

**SIMPLE ENGLISH**  
A test that cannot be run or finished because something is blocking it.

---

### 230. False Positive

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-230-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** False Positive  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** False Positive  
**Traducción:** Falso positivo

**CONCEPTO**  
Resultado que indica un problema cuando la condición problemática que se busca no está presente.

**EJEMPLO PRÁCTICO**  
Un test falla por un selector obsoleto aunque la función opere bien.

**TECHNICAL ENGLISH**  
A result indicating a problem when the target problem is not present.

**SIMPLE ENGLISH**  
A test reports a problem that is not actually there.

#### QA-230-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de señal dio la prueba respecto al defecto del producto?

**ESCENARIO PRÁCTICO**  
La automatización alerta de un botón roto, pero se verifica que el producto funciona y el selector de la prueba es incorrecto.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** False Positive  
**Traducción:** Falso positivo

**CONCEPTO**  
Resultado que indica un problema cuando la condición problemática que se busca no está presente.

**¿POR QUÉ ES CORRECTO?**  
Informó un problema del producto que no existía.

**TECHNICAL ENGLISH**  
A result indicating a problem when the target problem is not present.

**SIMPLE ENGLISH**  
A test reports a problem that is not actually there.

---

### 231. False Negative

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Test Management and Reviews

#### QA-231-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Título:** False Negative  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** False Negative  
**Traducción:** Falso negativo

**CONCEPTO**  
Resultado que no indica un problema pese a que la condición problemática que se busca está presente.

**EJEMPLO PRÁCTICO**  
Un test pasa porque nunca comprueba el importe incorrecto.

**TECHNICAL ENGLISH**  
A result failing to indicate a problem that is actually present.

**SIMPLE ENGLISH**  
A test misses a problem that really exists.

#### QA-231-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Test Management and Reviews  
**Categoría:** TEST ACTIVITY / ARTIFACT  
**Pregunta:** ¿Qué tipo de resultado produjo respecto al defecto?

**ESCENARIO PRÁCTICO**  
Un defecto de cálculo está presente, pero el caso pasa porque solo verifica que la página carga.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** False Negative  
**Traducción:** Falso negativo

**CONCEPTO**  
Resultado que no indica un problema pese a que la condición problemática que se busca está presente.

**¿POR QUÉ ES CORRECTO?**  
La prueba no detectó una condición problemática existente.

**TECHNICAL ENGLISH**  
A result failing to indicate a problem that is actually present.

**SIMPLE ENGLISH**  
A test misses a problem that really exists.

---


## Ampliación C — API, web y automatización

**Consulta técnica del módulo:** [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference) · [Postman Docs](https://learning.postman.com/docs/getting-started/overview/) · [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)

### 232. HTTP Method

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-232-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** HTTP Method  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** HTTP Method  
**Traducción:** Método HTTP
**Nombre completo:** Hypertext Transfer Protocol Method

**CONCEPTO**  
Componente de una solicitud HTTP que expresa la semántica de la operación solicitada sobre un recurso.

**EJEMPLO PRÁCTICO**  
GET recupera una representación; POST suele enviar datos para procesamiento.

**TECHNICAL ENGLISH**  
The part of an HTTP request specifying the semantics of the requested operation.

**SIMPLE ENGLISH**  
A word telling the server what kind of operation the client requests.

#### QA-232-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué componente HTTP representan?

**ESCENARIO PRÁCTICO**  
QA diferencia GET, POST, PUT, PATCH y DELETE al documentar operaciones disponibles.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** HTTP Method  
**Traducción:** Método HTTP
**Nombre completo:** Hypertext Transfer Protocol Method

**CONCEPTO**  
Componente de una solicitud HTTP que expresa la semántica de la operación solicitada sobre un recurso.

**¿POR QUÉ ES CORRECTO?**  
Definen la semántica de la operación solicitada.

**TECHNICAL ENGLISH**  
The part of an HTTP request specifying the semantics of the requested operation.

**SIMPLE ENGLISH**  
A word telling the server what kind of operation the client requests.

---

### 233. HTTP Header

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-233-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** HTTP Header  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** HTTP Header  
**Traducción:** Encabezado HTTP
**Nombre completo:** Hypertext Transfer Protocol Header

**CONCEPTO**  
Campo de metadatos en una solicitud o respuesta HTTP que comunica información de control o representación.

**EJEMPLO PRÁCTICO**  
Content-Type: application/json.

**TECHNICAL ENGLISH**  
A metadata field in an HTTP message conveying control or representation information.

**SIMPLE ENGLISH**  
Extra information sent with an HTTP request or response.

#### QA-233-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué campos está configurando?

**ESCENARIO PRÁCTICO**  
QA añade Accept: application/json y Authorization al mensaje, sin modificar su cuerpo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** HTTP Header  
**Traducción:** Encabezado HTTP
**Nombre completo:** Hypertext Transfer Protocol Header

**CONCEPTO**  
Campo de metadatos en una solicitud o respuesta HTTP que comunica información de control o representación.

**¿POR QUÉ ES CORRECTO?**  
Son metadatos del mensaje HTTP, no su carga útil principal.

**TECHNICAL ENGLISH**  
A metadata field in an HTTP message conveying control or representation information.

**SIMPLE ENGLISH**  
Extra information sent with an HTTP request or response.

---

### 234. Query Parameter

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-234-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Query Parameter  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Query Parameter  
**Traducción:** Parámetro de consulta

**CONCEPTO**  
Parámetro incluido en la parte de consulta de una URI, normalmente después de ?, para suministrar valores a una operación.

**EJEMPLO PRÁCTICO**  
/products?category=books&page=2.

**TECHNICAL ENGLISH**  
A parameter in the query component of a URI used to supply operation values.

**SIMPLE ENGLISH**  
A value added after the question mark in a URL.

#### QA-234-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué tipo de parámetro es?

**ESCENARIO PRÁCTICO**  
QA modifica page=3 en /orders?page=3 para cambiar la página solicitada.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Query Parameter  
**Traducción:** Parámetro de consulta

**CONCEPTO**  
Parámetro incluido en la parte de consulta de una URI, normalmente después de ?, para suministrar valores a una operación.

**¿POR QUÉ ES CORRECTO?**  
Está en la parte de consulta de la URI, no dentro de la ruta.

**TECHNICAL ENGLISH**  
A parameter in the query component of a URI used to supply operation values.

**SIMPLE ENGLISH**  
A value added after the question mark in a URL.

---

### 235. Path Parameter

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-235-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Path Parameter  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Path Parameter  
**Traducción:** Parámetro de ruta

**CONCEPTO**  
Valor variable incluido en un segmento de ruta de una URI para identificar un recurso u operación.

**EJEMPLO PRÁCTICO**  
/users/{id} con id=42.

**TECHNICAL ENGLISH**  
A variable value embedded in a URI path segment.

**SIMPLE ENGLISH**  
A variable part inside the path of a URL.

#### QA-235-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué tipo de parámetro es?

**ESCENARIO PRÁCTICO**  
En /orders/57/items, el número 57 ocupa el segmento variable definido por /orders/{orderId}/items.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Path Parameter  
**Traducción:** Parámetro de ruta

**CONCEPTO**  
Valor variable incluido en un segmento de ruta de una URI para identificar un recurso u operación.

**¿POR QUÉ ES CORRECTO?**  
El valor forma parte de la ruta, no de la cadena de consulta.

**TECHNICAL ENGLISH**  
A variable value embedded in a URI path segment.

**SIMPLE ENGLISH**  
A variable part inside the path of a URL.

---

### 236. API Contract

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-236-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** API Contract  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** API Contract  
**Traducción:** Contrato de API

**CONCEPTO**  
Especificación acordada de operaciones, formatos, reglas y comportamientos esperados entre consumidores y proveedores de una API.

**EJEMPLO PRÁCTICO**  
Un documento OpenAPI define entradas, respuestas y códigos.

**TECHNICAL ENGLISH**  
An agreed specification of API operations, data formats, constraints, and behavior.

**SIMPLE ENGLISH**  
The agreement describing how an API should behave.

#### QA-236-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué acuerdo describe esa información?

**ESCENARIO PRÁCTICO**  
QA consulta una especificación que establece campos obligatorios, tipos, estados HTTP y operaciones soportadas.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** API Contract  
**Traducción:** Contrato de API

**CONCEPTO**  
Especificación acordada de operaciones, formatos, reglas y comportamientos esperados entre consumidores y proveedores de una API.

**¿POR QUÉ ES CORRECTO?**  
Define expectativas de comunicación entre consumidores y proveedor.

**TECHNICAL ENGLISH**  
An agreed specification of API operations, data formats, constraints, and behavior.

**SIMPLE ENGLISH**  
The agreement describing how an API should behave.

---

### 237. Contract Testing

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-237-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Contract Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Contract Testing  
**Traducción:** Pruebas de contrato

**CONCEPTO**  
Pruebas que verifican que un proveedor o consumidor cumple las expectativas acordadas de una interfaz.

**EJEMPLO PRÁCTICO**  
Validar que una respuesta incluye campos requeridos por un consumidor.

**TECHNICAL ENGLISH**  
Testing whether an interface provider or consumer conforms to agreed expectations.

**SIMPLE ENGLISH**  
Checking that services follow their agreed interface rules.

#### QA-237-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué enfoque usa?

**ESCENARIO PRÁCTICO**  
Un equipo verifica automáticamente que el servicio de pedidos continúa satisfaciendo los intercambios esperados por el servicio de facturación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Contract Testing  
**Traducción:** Pruebas de contrato

**CONCEPTO**  
Pruebas que verifican que un proveedor o consumidor cumple las expectativas acordadas de una interfaz.

**¿POR QUÉ ES CORRECTO?**  
Comprueba compatibilidad de la interfaz acordada, no todo el flujo funcional.

**TECHNICAL ENGLISH**  
Testing whether an interface provider or consumer conforms to agreed expectations.

**SIMPLE ENGLISH**  
Checking that services follow their agreed interface rules.

---

### 238. Schema Validation

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-238-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Schema Validation  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Schema Validation  
**Traducción:** Validación de esquema

**CONCEPTO**  
Comprobación de que los datos cumplen una estructura, tipos y restricciones definidos por un esquema.

**EJEMPLO PRÁCTICO**  
Validar que id es entero y email es obligatorio.

**TECHNICAL ENGLISH**  
Checking data against a defined structure, types, and constraints.

**SIMPLE ENGLISH**  
Checking whether data matches its expected structure.

#### QA-238-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué comprobación realiza?

**ESCENARIO PRÁCTICO**  
QA verifica automáticamente que una respuesta JSON incluye todos los campos requeridos y sus tipos correctos según una especificación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Schema Validation  
**Traducción:** Validación de esquema

**CONCEPTO**  
Comprobación de que los datos cumplen una estructura, tipos y restricciones definidos por un esquema.

**¿POR QUÉ ES CORRECTO?**  
Evalúa conformidad estructural de datos; no garantiza toda la lógica de negocio.

**TECHNICAL ENGLISH**  
Checking data against a defined structure, types, and constraints.

**SIMPLE ENGLISH**  
Checking whether data matches its expected structure.

---

### 239. Idempotency

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-239-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Idempotency  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Idempotency  
**Traducción:** Idempotencia

**CONCEPTO**  
Propiedad según la cual repetir una operación idéntica tiene el mismo efecto previsto en el estado que realizarla una vez.

**EJEMPLO PRÁCTICO**  
Repetir un PUT que establece el mismo estado.

**TECHNICAL ENGLISH**  
The property that repeated identical operations have the same intended state effect as a single operation.

**SIMPLE ENGLISH**  
Repeating an operation has the same intended effect as doing it once.

#### QA-239-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué propiedad se está verificando?

**ESCENARIO PRÁCTICO**  
QA envía dos veces la misma operación con una clave acordada y comprueba que solo se crea un cobro.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Idempotency  
**Traducción:** Idempotencia

**CONCEPTO**  
Propiedad según la cual repetir una operación idéntica tiene el mismo efecto previsto en el estado que realizarla una vez.

**¿POR QUÉ ES CORRECTO?**  
Los reintentos no producen efectos de estado adicionales; la respuesta puede variar.

**TECHNICAL ENGLISH**  
The property that repeated identical operations have the same intended state effect as a single operation.

**SIMPLE ENGLISH**  
Repeating an operation has the same intended effect as doing it once.

---

### 240. Pagination

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-240-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Pagination  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Pagination  
**Traducción:** Paginación

**CONCEPTO**  
Mecanismo que divide una colección de resultados en partes para recuperarlas progresivamente.

**EJEMPLO PRÁCTICO**  
Obtener 20 productos por solicitud mediante un cursor.

**TECHNICAL ENGLISH**  
A mechanism dividing a collection of results into portions retrieved incrementally.

**SIMPLE ENGLISH**  
Splitting a long list of results into smaller pages.

#### QA-240-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué mecanismo usa?

**ESCENARIO PRÁCTICO**  
Una API contiene miles de pedidos y devuelve lotes con un cursor para solicitar el siguiente grupo.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Pagination  
**Traducción:** Paginación

**CONCEPTO**  
Mecanismo que divide una colección de resultados en partes para recuperarlas progresivamente.

**¿POR QUÉ ES CORRECTO?**  
Permite recorrer una colección en partes.

**TECHNICAL ENGLISH**  
A mechanism dividing a collection of results into portions retrieved incrementally.

**SIMPLE ENGLISH**  
Splitting a long list of results into smaller pages.

---

### 241. CRUD

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-241-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** CRUD  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** CRUD  
**Traducción:** Crear, leer, actualizar y eliminar
**Nombre completo:** Create, Read, Update, Delete

**CONCEPTO**  
Conjunto de cuatro operaciones básicas sobre datos: Create, Read, Update y Delete.

**EJEMPLO PRÁCTICO**  
Crear, consultar, modificar y eliminar un usuario.

**TECHNICAL ENGLISH**  
The four basic data operations: create, read, update, and delete.

**SIMPLE ENGLISH**  
Four basic ways to work with stored data.

#### QA-241-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué acrónimo agrupa esas operaciones?

**ESCENARIO PRÁCTICO**  
QA diseña cuatro grupos de casos para insertar, consultar, modificar y borrar registros.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** CRUD  
**Traducción:** Crear, leer, actualizar y eliminar
**Nombre completo:** Create, Read, Update, Delete

**CONCEPTO**  
Conjunto de cuatro operaciones básicas sobre datos: Create, Read, Update y Delete.

**¿POR QUÉ ES CORRECTO?**  
Representa operaciones sobre datos; no es una equivalencia rígida con métodos HTTP.

**TECHNICAL ENGLISH**  
The four basic data operations: create, read, update, and delete.

**SIMPLE ENGLISH**  
Four basic ways to work with stored data.

---

### 242. Cookie

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-242-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Cookie  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Cookie  
**Traducción:** Cookie

**CONCEPTO**  
Dato pequeño que un servidor puede pedir al navegador que almacene y reenvíe según sus atributos y reglas de alcance.

**EJEMPLO PRÁCTICO**  
Guardar un identificador de sesión con HttpOnly y Secure.

**TECHNICAL ENGLISH**  
A small piece of data stored by a browser and sent with eligible HTTP requests.

**SIMPLE ENGLISH**  
A small value a website can store in a browser and receive later.

#### QA-242-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué mecanismo utiliza?

**ESCENARIO PRÁCTICO**  
Una respuesta HTTP solicita al navegador guardar un pequeño valor con atributos de dominio, ruta, vencimiento y Secure; el navegador lo reenvía cuando corresponde.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Cookie  
**Traducción:** Cookie

**CONCEPTO**  
Dato pequeño que un servidor puede pedir al navegador que almacene y reenvíe según sus atributos y reglas de alcance.

**¿POR QUÉ ES CORRECTO?**  
El navegador almacena y reenvía ese dato según las reglas de alcance HTTP.

**TECHNICAL ENGLISH**  
A small piece of data stored by a browser and sent with eligible HTTP requests.

**SIMPLE ENGLISH**  
A small value a website can store in a browser and receive later.

---

### 243. Session

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-243-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Session  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Session  
**Traducción:** Sesión

**CONCEPTO**  
Contexto lógico que permite relacionar interacciones sucesivas de un usuario o cliente durante un período.

**EJEMPLO PRÁCTICO**  
Mantener el estado de un usuario hasta cerrar sesión.

**TECHNICAL ENGLISH**  
A logical context linking related interactions of a user or client over time.

**SIMPLE ENGLISH**  
A way to keep related user interactions connected over time.

#### QA-243-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué contexto mantiene el sistema?

**ESCENARIO PRÁCTICO**  
Después de identificarse, un usuario conserva su estado autenticado entre varias solicitudes hasta que cierra sesión o expira el período.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Session  
**Traducción:** Sesión

**CONCEPTO**  
Contexto lógico que permite relacionar interacciones sucesivas de un usuario o cliente durante un período.

**¿POR QUÉ ES CORRECTO?**  
Relaciona interacciones durante un período y no es necesariamente un token concreto.

**TECHNICAL ENGLISH**  
A logical context linking related interactions of a user or client over time.

**SIMPLE ENGLISH**  
A way to keep related user interactions connected over time.

---

### 244. API Response Time

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** API and Automation Essentials

#### QA-244-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** API Response Time  
**Pregunta:** ¿Qué mide o representa este concepto?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** API Response Time  
**Traducción:** Tiempo de respuesta de API

**CONCEPTO**  
Tiempo transcurrido entre una solicitud y la recepción de la respuesta según puntos de medición definidos.

**EJEMPLO PRÁCTICO**  
Medir 180 ms para recibir una respuesta completa.

**TECHNICAL ENGLISH**  
The elapsed time between an API request and response according to defined measurement points.

**SIMPLE ENGLISH**  
How long an API takes to respond to a request.

#### QA-244-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué métrica mide?

**ESCENARIO PRÁCTICO**  
QA registra el tiempo desde que envía cada solicitud hasta que recibe su respuesta y compara con el límite acordado.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** API Response Time  
**Traducción:** Tiempo de respuesta de API

**CONCEPTO**  
Tiempo transcurrido entre una solicitud y la recepción de la respuesta según puntos de medición definidos.

**¿POR QUÉ ES CORRECTO?**  
Cuantifica duración de la interacción, distinta del número de solicitudes por segundo.

**TECHNICAL ENGLISH**  
The elapsed time between an API request and response according to defined measurement points.

**SIMPLE ENGLISH**  
How long an API takes to respond to a request.

---

### 245. Continuous Integration

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-245-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Continuous Integration  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Continuous Integration  
**Traducción:** Integración continua

**CONCEPTO**  
Práctica de integrar cambios frecuentemente y validar las integraciones mediante comprobaciones automatizadas.

**EJEMPLO PRÁCTICO**  
Ejecutar build y pruebas tras cambios integrados.

**TECHNICAL ENGLISH**  
Frequently integrating changes and validating integrations with automated checks.

**SIMPLE ENGLISH**  
Frequently combining code changes and checking them automatically.

#### QA-245-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué práctica específica aplica?

**ESCENARIO PRÁCTICO**  
Cada cambio se integra frecuentemente en la línea compartida y se valida automáticamente para detectar conflictos y defectos temprano.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Continuous Integration  
**Traducción:** Integración continua

**CONCEPTO**  
Práctica de integrar cambios frecuentemente y validar las integraciones mediante comprobaciones automatizadas.

**¿POR QUÉ ES CORRECTO?**  
Se centra en la integración frecuente y su validación, no en publicar versiones.

**TECHNICAL ENGLISH**  
Frequently integrating changes and validating integrations with automated checks.

**SIMPLE ENGLISH**  
Frequently combining code changes and checking them automatically.

---

### 246. Continuous Delivery

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-246-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Continuous Delivery  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Continuous Delivery  
**Traducción:** Entrega continua

**CONCEPTO**  
Práctica de mantener cambios validados en un estado listo para publicar, con posible decisión manual de despliegue.

**EJEMPLO PRÁCTICO**  
Pipeline prepara una versión lista para publicar previa aprobación.

**TECHNICAL ENGLISH**  
Keeping validated changes in a releasable state, with deployment potentially requiring approval.

**SIMPLE ENGLISH**  
Keeping software ready to release whenever the team decides.

#### QA-246-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué práctica aplica?

**ESCENARIO PRÁCTICO**  
Cada cambio validado genera un paquete publicable, pero un responsable debe autorizar su despliegue en producción.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Continuous Delivery  
**Traducción:** Entrega continua

**CONCEPTO**  
Práctica de mantener cambios validados en un estado listo para publicar, con posible decisión manual de despliegue.

**¿POR QUÉ ES CORRECTO?**  
La versión queda lista para entregar sin exigir despliegue automático.

**TECHNICAL ENGLISH**  
Keeping validated changes in a releasable state, with deployment potentially requiring approval.

**SIMPLE ENGLISH**  
Keeping software ready to release whenever the team decides.

---

### 247. Continuous Deployment

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** API and Automation Essentials

#### QA-247-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Continuous Deployment  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Continuous Deployment  
**Traducción:** Despliegue continuo

**CONCEPTO**  
Práctica de desplegar automáticamente en producción los cambios que superan los controles establecidos.

**EJEMPLO PRÁCTICO**  
Publicar cada cambio que supera los controles automáticos.

**TECHNICAL ENGLISH**  
Automatically deploying changes to production after required checks succeed.

**SIMPLE ENGLISH**  
Automatically putting validated changes into production.

#### QA-247-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué práctica específica aplica?

**ESCENARIO PRÁCTICO**  
Los cambios integrados que pasan todas las puertas de calidad llegan automáticamente a producción sin aprobación manual de cada versión.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Continuous Deployment  
**Traducción:** Despliegue continuo

**CONCEPTO**  
Práctica de desplegar automáticamente en producción los cambios que superan los controles establecidos.

**¿POR QUÉ ES CORRECTO?**  
Automatiza el paso a producción; la entrega continua no exige hacerlo.

**TECHNICAL ENGLISH**  
Automatically deploying changes to production after required checks succeed.

**SIMPLE ENGLISH**  
Automatically putting validated changes into production.

---

### 248. Wait Condition

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** API and Automation Essentials

#### QA-248-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Título:** Wait Condition  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Wait Condition  
**Traducción:** Condición de espera

**CONCEPTO**  
Condición explícita o implícita cuya satisfacción permite continuar una prueba automatizada cuando el sistema está listo.

**EJEMPLO PRÁCTICO**  
Esperar a que aparezca un botón habilitado.

**TECHNICAL ENGLISH**  
A condition that must be satisfied before automated test execution proceeds.

**SIMPLE ENGLISH**  
A condition a test waits for before taking the next action.

#### QA-248-B · Aplicación práctica

**ANVERSO**

**Encabezado:** API and Automation Essentials  
**Categoría:** API / AUTOMATION CONCEPT  
**Pregunta:** ¿Qué mecanismo usa?

**ESCENARIO PRÁCTICO**  
Para evitar fallos intermitentes, QA configura el script para continuar solo cuando el elemento esté visible y habilitado, en vez de dormir siempre cinco segundos.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Wait Condition  
**Traducción:** Condición de espera

**CONCEPTO**  
Condición explícita o implícita cuya satisfacción permite continuar una prueba automatizada cuando el sistema está listo.

**¿POR QUÉ ES CORRECTO?**  
Sincroniza la prueba con un estado verificable, no con una pausa arbitraria.

**TECHNICAL ENGLISH**  
A condition that must be satisfied before automated test execution proceeds.

**SIMPLE ENGLISH**  
A condition a test waits for before taking the next action.

---


## Ampliación D — Trabajo práctico de QA

**Consulta técnica del módulo:** [ISTQB Glossary](https://glossary.istqb.org/) · convenciones habituales de QA (pueden variar por organización).

### 249. Manual Testing

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Practical QA

#### QA-249-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Manual Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Manual Testing  
**Traducción:** Pruebas manuales

**CONCEPTO**  
Pruebas cuyas acciones o evaluaciones son realizadas principalmente por una persona, con posible apoyo de herramientas.

**EJEMPLO PRÁCTICO**  
QA realiza una compra y revisa visualmente el recibo.

**TECHNICAL ENGLISH**  
Testing in which a person primarily performs test actions or evaluations.

**SIMPLE ENGLISH**  
A person performs the test instead of having code run all its steps.

#### QA-249-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué modalidad usa?

**ESCENARIO PRÁCTICO**  
Una persona sigue casos y compara resultados de una interfaz, sin que un script ejecute las acciones principales.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Manual Testing  
**Traducción:** Pruebas manuales

**CONCEPTO**  
Pruebas cuyas acciones o evaluaciones son realizadas principalmente por una persona, con posible apoyo de herramientas.

**¿POR QUÉ ES CORRECTO?**  
La ejecución y evaluación principal dependen de una persona.

**TECHNICAL ENGLISH**  
Testing in which a person primarily performs test actions or evaluations.

**SIMPLE ENGLISH**  
A person performs the test instead of having code run all its steps.

---

### 250. Defect Report Status

**Origen:** Ampliación recomendada · **Prioridad:** P1 · **Módulo:** Practical QA

#### QA-250-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Defect Report Status  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Defect Report Status  
**Traducción:** Estado de un defecto

**CONCEPTO**  
Etiqueta que representa la situación actual de un reporte dentro del flujo de gestión de defectos.

**EJEMPLO PRÁCTICO**  
Open, In Progress, Resolved o Closed.

**TECHNICAL ENGLISH**  
A label representing a defect report's current position in its management workflow.

**SIMPLE ENGLISH**  
A label showing where a reported problem is in the workflow.

#### QA-250-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué atributo del reporte cambió?

**ESCENARIO PRÁCTICO**  
Un ticket está marcado como Reopened después de que una reparación no resolvió el problema.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Defect Report Status  
**Traducción:** Estado de un defecto

**CONCEPTO**  
Etiqueta que representa la situación actual de un reporte dentro del flujo de gestión de defectos.

**¿POR QUÉ ES CORRECTO?**  
Identifica la situación actual, no todo el ciclo de vida.

**TECHNICAL ENGLISH**  
A label representing a defect report's current position in its management workflow.

**SIMPLE ENGLISH**  
A label showing where a reported problem is in the workflow.

---

### 251. Known Issue

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** Practical QA

#### QA-251-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Known Issue  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Known Issue  
**Traducción:** Problema conocido

**CONCEPTO**  
Problema identificado y documentado que continúa presente o tiene una limitación reconocida.

**EJEMPLO PRÁCTICO**  
La versión tiene una limitación de exportación documentada.

**TECHNICAL ENGLISH**  
An identified and documented issue that remains present or has a recognized limitation.

**SIMPLE ENGLISH**  
A documented problem that the team already knows about.

#### QA-251-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Cómo se denomina ese problema?

**ESCENARIO PRÁCTICO**  
QA encuentra en las notas de lanzamiento una limitación confirmada que todavía no se corrige.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Known Issue  
**Traducción:** Problema conocido

**CONCEPTO**  
Problema identificado y documentado que continúa presente o tiene una limitación reconocida.

**¿POR QUÉ ES CORRECTO?**  
Está reconocido y documentado, aunque su solución esté pendiente.

**TECHNICAL ENGLISH**  
An identified and documented issue that remains present or has a recognized limitation.

**SIMPLE ENGLISH**  
A documented problem that the team already knows about.

---

### 252. Workaround

**Origen:** Ampliación recomendada · **Prioridad:** P2 · **Módulo:** Practical QA

#### QA-252-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Workaround  
**Pregunta:** ¿Qué significa este concepto en QA?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Workaround  
**Traducción:** Solución alternativa temporal

**CONCEPTO**  
Procedimiento que permite reducir o evitar el impacto de un problema sin corregir su causa.

**EJEMPLO PRÁCTICO**  
Exportar en CSV mientras falla la exportación PDF.

**TECHNICAL ENGLISH**  
A temporary procedure reducing or avoiding a problem without correcting its cause.

**SIMPLE ENGLISH**  
A temporary way to avoid a problem without fixing it.

#### QA-252-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué tipo de solución ofrece?

**ESCENARIO PRÁCTICO**  
Mientras se corrige un defecto de impresión, soporte indica descargar el archivo y abrirlo en otra aplicación.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Workaround  
**Traducción:** Solución alternativa temporal

**CONCEPTO**  
Procedimiento que permite reducir o evitar el impacto de un problema sin corregir su causa.

**¿POR QUÉ ES CORRECTO?**  
Permite continuar la tarea sin resolver la causa del defecto.

**TECHNICAL ENGLISH**  
A temporary procedure reducing or avoiding a problem without correcting its cause.

**SIMPLE ENGLISH**  
A temporary way to avoid a problem without fixing it.

---

### 253. Reliability Testing

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** Practical QA

#### QA-253-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Reliability Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Reliability Testing  
**Traducción:** Pruebas de fiabilidad

**CONCEPTO**  
Evaluación de que el producto realiza sus funciones requeridas bajo condiciones definidas durante un período especificado.

**EJEMPLO PRÁCTICO**  
Ejecutar un servicio durante 24 horas y registrar fallos.

**TECHNICAL ENGLISH**  
Testing whether required functions are performed under stated conditions for a specified period.

**SIMPLE ENGLISH**  
Checking whether software keeps working correctly over time.

#### QA-253-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué atributo de calidad evalúa?

**ESCENARIO PRÁCTICO**  
QA observa durante varios días si un servicio sigue realizando correctamente sus funciones bajo condiciones normales.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Reliability Testing  
**Traducción:** Pruebas de fiabilidad

**CONCEPTO**  
Evaluación de que el producto realiza sus funciones requeridas bajo condiciones definidas durante un período especificado.

**¿POR QUÉ ES CORRECTO?**  
Busca funcionamiento correcto y sostenido, no solo velocidad.

**TECHNICAL ENGLISH**  
Testing whether required functions are performed under stated conditions for a specified period.

**SIMPLE ENGLISH**  
Checking whether software keeps working correctly over time.

---

### 254. Recovery Testing

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** Practical QA

#### QA-254-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Recovery Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Recovery Testing  
**Traducción:** Pruebas de recuperación

**CONCEPTO**  
Evaluación de la capacidad del sistema para restablecer operación y datos tras interrupciones o fallos.

**EJEMPLO PRÁCTICO**  
Verificar recuperación tras reiniciar un servicio en pruebas.

**TECHNICAL ENGLISH**  
Testing whether a system can restore operation and data after failures or interruptions.

**SIMPLE ENGLISH**  
Checking whether a system can recover after a failure.

#### QA-254-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué tipo de prueba realiza?

**ESCENARIO PRÁCTICO**  
En un entorno autorizado, QA interrumpe un servicio controladamente y comprueba que restaura operaciones sin perder registros.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Recovery Testing  
**Traducción:** Pruebas de recuperación

**CONCEPTO**  
Evaluación de la capacidad del sistema para restablecer operación y datos tras interrupciones o fallos.

**¿POR QUÉ ES CORRECTO?**  
Evalúa recuperación después del fallo, no solo resistencia antes de él.

**TECHNICAL ENGLISH**  
Testing whether a system can restore operation and data after failures or interruptions.

**SIMPLE ENGLISH**  
Checking whether a system can recover after a failure.

---

### 255. Internationalization Testing

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** Practical QA

#### QA-255-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Internationalization Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Internationalization Testing  
**Traducción:** Pruebas de internacionalización

**CONCEPTO**  
Evaluación de que el producto puede adaptarse a distintos idiomas y regiones sin cambios estructurales importantes.

**EJEMPLO PRÁCTICO**  
Verificar Unicode, texto de derecha a izquierda y formatos configurables.

**TECHNICAL ENGLISH**  
Testing whether a product can support multiple locales without substantial structural changes.

**SIMPLE ENGLISH**  
Checking whether software can support different languages and regions.

#### QA-255-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué enfoque aplica?

**ESCENARIO PRÁCTICO**  
QA revisa que la arquitectura admite varios idiomas, cadenas largas y calendarios configurables antes de crear una traducción concreta.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Internationalization Testing  
**Traducción:** Pruebas de internacionalización

**CONCEPTO**  
Evaluación de que el producto puede adaptarse a distintos idiomas y regiones sin cambios estructurales importantes.

**¿POR QUÉ ES CORRECTO?**  
Evalúa capacidad de adaptación general, no la adecuación a una región específica.

**TECHNICAL ENGLISH**  
Testing whether a product can support multiple locales without substantial structural changes.

**SIMPLE ENGLISH**  
Checking whether software can support different languages and regions.

---

### 256. Soak Testing

**Origen:** Ampliación recomendada · **Prioridad:** P3 · **Módulo:** Practical QA

#### QA-256-A · Comprensión conceptual

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Título:** Soak Testing  
**Pregunta:** ¿En qué consiste este enfoque de prueba?  
**Instrucción:** Explícalo con tus propias palabras.

**REVERSO**

**Término:** Soak Testing  
**Traducción:** Pruebas de resistencia prolongada

**CONCEPTO**  
Pruebas de rendimiento bajo una carga sostenida durante un período extendido para descubrir degradación progresiva.

**EJEMPLO PRÁCTICO**  
Mantener carga habitual durante 24 horas y medir memoria.

**TECHNICAL ENGLISH**  
Performance testing under sustained load over an extended period to detect degradation.

**SIMPLE ENGLISH**  
Testing a system under continuous load for a long time.

#### QA-256-B · Aplicación práctica

**ANVERSO**

**Encabezado:** Practical QA  
**Categoría:** TEST CONCEPT / PRACTICE  
**Pregunta:** ¿Qué modalidad aplica?

**ESCENARIO PRÁCTICO**  
QA ejecuta tráfico estable durante toda la noche para detectar fugas de memoria y aumento gradual de latencia.

**Instrucción:** Identifica el concepto en inglés.

**REVERSO**

**Término:** Soak Testing  
**Traducción:** Pruebas de resistencia prolongada

**CONCEPTO**  
Pruebas de rendimiento bajo una carga sostenida durante un período extendido para descubrir degradación progresiva.

**¿POR QUÉ ES CORRECTO?**  
El factor clave es la duración de carga sostenida, no superar límites de capacidad.

**TECHNICAL ENGLISH**  
Performance testing under sustained load over an extended period to detect degradation.

**SIMPLE ENGLISH**  
Testing a system under continuous load for a long time.

---

## 4. Fuentes y referencias de consulta

Referencias principales consultadas para orientar la terminología y la clasificación. Las tarjetas contienen explicaciones y escenarios originales de estudio; los enlaces permiten consultar las definiciones y especificaciones auténticas cuando se necesiten.

- [ISTQB — CTFL Syllabus v4.0.1 (PDF, 15 de septiembre de 2024)](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf): actividades, principios, niveles, técnicas, gestión y riesgos.
- [ISTQB — Official Glossary](https://glossary.istqb.org/): terminología de pruebas; comprobar individualmente los términos y sus sinónimos.
- [ISTQB — Foundation Level certification](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/): alcance y materiales del examen.
- [Scrum Guide, noviembre de 2020](https://scrumguides.org/scrum-guide.html): marco, eventos, artefactos y compromisos.
- [MDN — HTTP Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference), [HTTP Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) y [Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status).
- [Postman Docs](https://learning.postman.com/docs/getting-started/overview/) y [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/).
- [Git documentation](https://git-scm.com/docs/git) y [Docker Glossary](https://docs.docker.com/reference/glossary/).
- [JUnit User Guide](https://docs.junit.org/5.12.1/user-guide/index.html), [TestNG](https://testng.org/documentation.html), [pytest](https://docs.pytest.org/) y [Cucumber](https://cucumber.io/docs/cucumber/api/).

Documentación adicional sugerida para practicar (no implica que todas sus páginas se hayan consultado para esta edición): [Selenium](https://www.selenium.dev/documentation/), [Cypress](https://docs.cypress.io/), [Playwright](https://playwright.dev/docs/intro), [Appium](https://appium.io/docs/en/latest/), [GraphQL](https://graphql.org/learn/) y [OpenAPI](https://spec.openapis.org/oas/latest.html).

## 5. Control de integridad del contenido

- 196 conceptos de la lista inicial conservados; 60 añadidos.
- 256 conceptos únicos (sin duplicación literal de nombres; los sinónimos intencionales se conservan).
- 256 anversos de comprensión y sus reversos completos.
- 256 anversos de aplicación y sus reversos completos.
- 512 tarjetas en total. Cada tarjeta tiene ID individual y cada reverso contiene explicación en español, ejemplo o justificación, Technical English y Simple English.

**Fin del documento.**
