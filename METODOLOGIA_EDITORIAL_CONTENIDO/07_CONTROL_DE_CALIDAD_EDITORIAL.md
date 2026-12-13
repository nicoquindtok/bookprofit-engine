# Control de calidad editorial

## 1. Arquitectura de cuatro capas

1. **Análisis determinista:** señales reproducibles de estructura, repetición, concentración, distribución, legibilidad aproximada, terminología, marcadores y referencias.
2. **Evaluación semántica independiente:** lectura del manuscrito canónico exacto con rúbrica; cuando sea posible, sin puntuaciones previas.
3. **Revisión externa o humana:** evidencia adicional y aceptación reservada; una evaluación histórica no se presenta como prueba ejecutada ahora.
4. **Postvalidación:** repetición de controles afectados y lectura integral de la versión corregida.

Ninguna capa sustituye a las otras. Una herramienta cuantitativa no determina calidad, plagio, originalidad, verdad, seguridad, emoción del lector, viabilidad comercial ni autoría humana/IA.

## 2. Gate de manuscrito

Criterio establecido para no ficción práctica:

- resultado ponderado `>= 8,5/10`;
- cada dimensión aplicable `>= 8,0/10`;
- cero hallazgos críticos;
- toda dimensión `N/A` justificada y pesos restantes normalizados;
- toda puntuación respaldada por evidencia localizada.

Resultados:

- **Aprobado:** sin defectos bloqueantes ni condiciones abiertas.
- **Aprobado con condiciones:** solo observaciones menores con responsable y plazo.
- **Rechazado:** errores que impiden avanzar.

La aceptación humana sigue separada del gate analítico.

## 3. Rúbrica y pesos

| Dimensión | Peso | Pregunta central |
|---|---:|---|
| Estructura | 10% | ¿La progresión, apertura, transiciones y resoluciones sostienen el uso previsto? |
| Utilidad práctica | 15% | ¿El lector puede decidir o actuar con instrucciones aplicables? |
| Desarrollo | 10% | ¿Las ideas, método, ejemplos y resoluciones tienen profundidad suficiente? |
| Originalidad | 10% | ¿La diferencia es sustantiva y no copia una obra o método? |
| Seguridad y veracidad | 10% | ¿Las afirmaciones, fuentes, escenarios y límites son responsables? |
| Naturalidad | 15% | ¿El idioma es idiomático, adulto y no formulaico? |
| Conexión con el lector | 10% | ¿Existe reconocimiento preciso, relevancia y validación no paternalista? |
| Variedad narrativa | 10% | ¿La forma varía con función sin monotonía ni ganchos mecánicos? |
| Valor comercial | 10% | ¿El libro cumple la promesa, muestra diferencia y corresponde a su mercado? |

El Reader Connection Method se evalúa dentro de estas dimensiones y no recibe una segunda puntuación.

## 4. Hallazgos

Cada hallazgo registra:

- ID;
- dimensión;
- ubicación y evidencia;
- severidad: `critical`, `major`, `moderate`, `minor`;
- impacto para el lector o negocio;
- corrección propuesta;
- confianza y limitación;
- estado.

Un crítico bloquea aunque la media supere el umbral.

## 5. Ciclo de corrección

`redacción → versión/hash congelados → análisis → evaluación semántica independiente → corrección localizada → postvalidación → aceptación humana`.

- Preservar la versión anterior.
- Corregir defectos localizados, no regenerar capítulos completos sin necesidad.
- Prohibir reemplazos masivos sin lectura contextual.
- Prohibir relleno o cambios destinados solo a mejorar una métrica.
- Repetir controles afectados y una lectura integral final.
- Máximo inicial: tres ciclos. Un cuarto requiere decisión humana.

## 6. Señales deterministas

Un perfil versionado por libro/idioma/género puede medir:

- términos y expresiones por 1.000 palabras elegibles, globales y por capítulo;
- párrafos duplicados exactos;
- n-gramas repetidos;
- similitud léxica entre párrafos;
- inicios repetidos y construcciones configuradas;
- longitud de oración y párrafo;
- diversidad léxica aproximada;
- legibilidad aproximada;
- palabras por capítulo y tipo de contenido;
- variantes terminológicas;
- preguntas dirigidas al lector, promesas y fórmulas de teaser;
- encabezados requeridos;
- marcadores prohibidos y consistencia básica de enlaces.

Separar texto narrativo, ejercicios y programas de índices, referencias, glosarios y tablas. Las exclusiones evitan que una estructura legítima deforme las métricas.

### Configuración de referencia conservada

Estos valores proceden del perfil de no ficción práctica del piloto y no son estándares universales. Cada libro deriva y versiona su propio perfil.

| Señal | en-US de referencia | es de referencia |
|---|---:|---:|
| Longitud mínima de párrafo para duplicación exacta | 80 caracteres | 60 caracteres |
| Palabras usadas para comparar inicios | 3 | 3 |
| Repeticiones mínimas de inicio | 5 | 4 |
| Tamaños de n-grama | 4, 5, 6 | 4, 5 |
| Repeticiones mínimas de n-grama | 5 | 4 |
| Palabras mínimas en párrafo similar | 22 | 18 |
| Jaccard léxico de señal | 0,58 | 0,62 |

Los perfiles de referencia también controlaron saturación de terminología central, imperativos negativos, construcciones repetidas, teasers vacíos, preguntas al lector y frases explícitas de promesa. Los términos y umbrales exactos deben derivarse del método y la voz de cada libro; reutilizarlos a ciegas sería un error.

Un perfil genérico sirve para pruebas, no para aprobar una edición. Los falsos positivos del idioma se corrigen en el perfil; no se deforma el manuscrito para satisfacerlos.

## 7. Controles semánticos obligatorios

- alcance respecto del brief;
- objetivos del índice y plan por capítulo;
- profundidad y utilidad;
- desarrollo del método;
- calidad y honestidad de ejemplos/ejercicios;
- originalidad y semejanza excesiva;
- afirmaciones y fuentes;
- naturalidad frente a mera corrección gramatical;
- redundancia semántica, saturación terminológica y tono administrativo;
- carga cognitiva y orden mínimo/completo;
- conexión, variedad y retención;
- promesas y anticipaciones resueltas;
- correspondencia entre título, subtítulo, descripción y contenido;
- estimación de muestra con limitaciones;
- extensión planificada frente a real, sin rellenar.

## 8. Originalidad

La revisión interna debe:

- comprobar nombres, secuencias, ejercicios y formulaciones contra fuentes documentadas;
- distinguir prácticas comunes de elementos distintivos;
- detectar frases o estructuras demasiado cercanas;
- confirmar que ejemplos y escenas son propios o correctamente licenciados;
- declarar la limitación si no existe comparación externa de corpus o revisión jurídica.

Una búsqueda exacta o ausencia de duplicados no prueba originalidad completa.

## 9. Traducción y localización

Además de la rúbrica general:

- identificar fuente exacta;
- comparar estructura y partes;
- comprobar omisiones/adiciones;
- conservar significado, tono, intención y exigencia;
- revisar glosario, naturalidad y calcos;
- adaptar cultura/unidades;
- verificar promesas y seguridad;
- documentar IA y colaboradores;
- propagar cambios del maestro.

## 10. Lecciones reutilizables del piloto

1. La ausencia de duplicados y una gramática correcta no demuestran naturalidad, variedad ni conexión.
2. Los promedios globales pueden ocultar concentración por capítulo; revisar distribución local.
3. La conexión y el valor de muestra deben ser trazables mediante perfil, promesas y resoluciones.
4. Las formas completas antes de la versión mínima pueden elevar la carga de la audiencia con poca atención.
5. La repetición de terminología canónica puede ayudar a la consulta no lineal y cansar en lectura continua; decidir por función.
6. Un perfil genérico puede marcar palabras normales de otro idioma; corregir la configuración, no el texto.
7. La postvalidación independiente debe trabajar sobre el artefacto exacto y declarar si vio puntuaciones o promesas previas.
8. Las métricas solo son útiles cuando un cambio mejora al lector; optimizar números sin beneficio está prohibido.

## 11. Limitaciones que siempre se declaran

- heurísticas de legibilidad y sílabas;
- similitud léxica, no semántica;
- falta de detector fiable de autoría por IA;
- falta de prueba automática de verdad, seguridad u originalidad;
- contexto previo conocido por el evaluador;
- ausencia de revisor humano nativo;
- fuentes dinámicas no revalidadas;
- muestra estimada, no vista previa real;
- imposibilidad de declarar una comprobación ejecutada si no existe la herramienta o el artefacto exacto.
