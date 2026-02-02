# Script Optimization Suggestions for Better TTS
## Pasapalabra Script Analysis

This document analyzes your script and suggests improvements for better edge-tts pronunciation, without overwriting existing voice files.

---

## Key Issues Found

### 1. ❌ Numbers Not Written Out
TTS reads numbers awkwardly. Edge-TTS might pause unnaturally at long numbers.

### 2. ❌ Very Long Sentences
Some sentences have 4-5 clauses, which can cause:
- Unnatural pauses mid-sentence
- Loss of emphasis
- Rushed reading

### 3. ❌ Ellipsis (...) Usage
The "..." can cause awkward pauses or be ignored entirely by TTS.

### 4. ✅ Questions Properly Formatted
All questions use ¿ and ? correctly - good!

### 5. ✅ Bold Formatting Already Cleaned
The script removes ** markers - good!

---

## Section-by-Section Suggestions

### Section 1: Los Secretos de Producción de Pasapalabra

**Current (line 3):**
```
¿Alguna vez te has preguntado qué hay detrás de uno de los concursos más exitosos
de la televisión española? En este vídeo vamos a desvelar los secretos que nunca
te han contado sobre Pasapalabra. Descubre cómo es realmente la vida de un
concursante, cuántas veces van a grabar al plató, cuánto dinero ganan de verdad,
y lo más importante... cuánto se queda Hacienda si ganan el bote. ¡No te vayas!
Esto te va a sorprender.
```

**Issues:**
- Very long sentence with multiple "cuánto/cuántas" clauses
- Ellipsis "..." before "cuánto se queda"

**Suggested:**
```
¿Alguna vez te has preguntado qué hay detrás de uno de los concursos más exitosos
de la televisión española? En este vídeo vamos a desvelar los secretos que nunca
te han contado sobre Pasapalabra.

Descubre cómo es realmente la vida de un concursante. Cuántas veces van a grabar
al plató. Cuánto dinero ganan de verdad. Y lo más importante: cuánto se queda
Hacienda si ganan el bote.

¡No te vayas! Esto te va a sorprender.
```

**Why:** Shorter sentences with clear pauses. Replace "..." with ":" for more natural pacing.

---

### Section 2: El Ritmo de Grabación

**Current (line 7):**
```
Aquí viene la primera revelación: en Pasapalabra se graban aproximadamente
**3 programas diarios** durante 2 días a la semana... aunque a veces son 3 días.
```

**Issues:**
- "3 programas" → number not written out
- "2 días" → number not written out
- "3 días" → number not written out
- Ellipsis "..."

**Suggested:**
```
Aquí viene la primera revelación: en Pasapalabra se graban aproximadamente
**tres programas diarios** durante dos días a la semana, aunque a veces son tres días.
```

**Current (line 9):**
```
Pero esto tiene sus consecuencias. Los concursantes deben viajar a Madrid desde
sus ciudades de origen, pernoctar en hoteles, y pasar largas jornadas en los
estudios de Atresmedia en San Sebastián de los Reyes.
```

**Issue:** Long compound sentence

**Suggested:**
```
Pero esto tiene sus consecuencias. Los concursantes deben viajar a Madrid desde
sus ciudades de origen. Pernoctan en hoteles y pasan largas jornadas en los
estudios de Atresmedia en San Sebastián de los Reyes.
```

---

### Section 3: Un Día en el Plató

**Current (line 13):**
```
Prepárate, porque el día de grabación comienza... ¡el día anterior!
```

**Issue:** Ellipsis before exclamation

**Suggested:**
```
Prepárate, porque el día de grabación comienza ¡el día anterior!
```
(Remove "..." for smoother flow)

**Current (line 15):**
```
Por la mañana, tras el desayuno, se dirigen a los estudios. Allí se encuentran
en la cafetería, se ponen al día, e incluso... comparten palabras complicadas
que pueden salir en El Rosco.
```

**Issue:** Ellipsis and long compound sentence

**Suggested:**
```
Por la mañana, tras el desayuno, se dirigen a los estudios. Allí se encuentran
en la cafetería y se ponen al día. E incluso comparten palabras complicadas
que pueden salir en El Rosco.
```

**Current (line 17):**
```
Después del maquillaje, comienza la grabación de las pruebas que otorgan
segundos para el rosco. Tras una breve pausa de 10 minutos, llega el momento
más importante: la grabación de El Rosco.
```

**Issue:** "10 minutos" → number not written

**Suggested:**
```
Después del maquillaje, comienza la grabación de las pruebas que otorgan
segundos para el rosco. Tras una breve pausa de diez minutos, llega el momento
más importante: la grabación de El Rosco.
```

---

### Section 4: El Sistema de Pagos Diarios

**Current (line 23):**
```
La cantidad es de **1.200 euros por victoria**... una cifra superior al salario
mínimo interprofesional de España, que en 2025 es de 1.184€.
```

**Issues:**
- "1.200" → should be "mil doscientos"
- "2025" → should be "dos mil veinticinco"
- "1.184€" → should be "mil ciento ochenta y cuatro euros"
- Ellipsis "..."

**Suggested:**
```
La cantidad es de **mil doscientos euros por victoria**, una cifra superior al
salario mínimo interprofesional de España, que en dos mil veinticinco es de
mil ciento ochenta y cuatro euros.
```

**Current (line 25):**
```
Si ambos concursantes quedan empatados, cada uno recibe 600 euros.
```

**Issue:** "600" → should be written out

**Suggested:**
```
Si ambos concursantes quedan empatados, cada uno recibe seiscientos euros.
```

---

### Section 5: El Gran Premio

**Current (line 35):**
```
Hacienda retiene inicialmente el **19% del premio**. Por ejemplo, de un bote
de 1.816.000 euros (el que ganó Óscar Díaz), la Agencia Tributaria se queda
con aproximadamente 345.040 euros de entrada, y el concursante recibe unos
1.470.960 euros en su cuenta.
```

**Issues:**
- "19%" → "diecinueve por ciento"
- All large numbers should be written as "un millón ochocientos dieciséis mil euros" (or simplified)
- Long compound sentence

**Suggested:**
```
Hacienda retiene inicialmente el **diecinueve por ciento del premio**. Por ejemplo,
de un bote de un millón ochocientos dieciséis mil euros, el que ganó Óscar Díaz,
la Agencia Tributaria se queda con aproximadamente trescientos cuarenta y cinco
mil euros de entrada. Y el concursante recibe alrededor de un millón cuatrocientos
setenta mil euros en su cuenta.
```

---

### Section 6: La Fiscalidad

**Current (line 43-45):**
```
Además de la retención inicial del 19%, el concursante debe declarar el premio
en su Declaración de la Renta del año siguiente, ya que se considera una ganancia
patrimonial.

Aquí es donde la cosa se pone interesante: el porcentaje total que se lleva Hacienda
**varía según la comunidad autónoma de residencia**. Normalmente oscila entre el
43% y el 47% del premio total.
```

**Issues:**
- "19%" → "diecinueve por ciento"
- "43%" → "cuarenta y tres por ciento"
- "47%" → "cuarenta y siete por ciento"

**Suggested:**
```
Además de la retención inicial del diecinueve por ciento, el concursante debe
declarar el premio en su Declaración de la Renta del año siguiente, ya que se
considera una ganancia patrimonial.

Aquí es donde la cosa se pone interesante: el porcentaje total que se lleva
Hacienda **varía según la comunidad autónoma de residencia**. Normalmente oscila
entre el cuarenta y tres por ciento y el cuarenta y siete por ciento del premio total.
```

**Current (lines 49-53):**
```
- **Óscar Díaz** (de Madrid): pagó aproximadamente el **43,5%** de sus 1.816.000
euros, quedándose con unos **1.026.040 euros** netos.

- **Pablo Díaz** (de Tenerife, pero reside en Madrid): tuvo que pagar
aproximadamente el **45%**, llevándose alrededor de **1.000.000 de euros**
de sus 1.828.000 euros. Él mismo lo confirmó en El Hormiguero: "Aquí en Madrid
se queda como un millón limpio."
```

**Issues:**
- All percentages and numbers
- "43,5%" → "cuarenta y tres coma cinco por ciento"
- "45%" → "cuarenta y cinco por ciento"
- Large numbers should be simplified

**Suggested:**
```
Óscar Díaz, de Madrid, pagó aproximadamente el cuarenta y tres coma cinco por
ciento de su premio de un millón ochocientos dieciséis mil euros. Se quedó con
poco más de un millón de euros netos.

Pablo Díaz, de Tenerife pero residente en Madrid, tuvo que pagar aproximadamente
el cuarenta y cinco por ciento. Se llevó alrededor de un millón de euros de su
premio de un millón ochocientos veintiocho mil euros. Él mismo lo confirmó en
El Hormiguero: "Aquí en Madrid se queda como un millón limpio."
```

---

### Section 7: ¿Dejar el Trabajo para Concursar?

**Current (line 59):**
```
Como solo graban 2-3 días a la semana, la mayoría compatibiliza su vida laboral
con el concurso.
```

**Issue:** "2-3 días" → should be written out

**Suggested:**
```
Como solo graban dos o tres días a la semana, la mayoría compatibiliza su vida
laboral con el concurso.
```

---

### Section 8: Curiosidades de Producción

**Current (line 73):**
```
**Los Invitados:** Cada tres programas cambian los invitados famosos... 8 por
semana. Y sí, cobran: entre **1.000 y 3.000 euros por programa**, dependiendo
de su caché.
```

**Issues:**
- "Cada tres programas" → already good
- "8 por semana" → "ocho por semana"
- "1.000 y 3.000" → "mil y tres mil"
- Ellipsis

**Suggested:**
```
**Los Invitados:** Cada tres programas cambian los invitados famosos, ocho por
semana. Y sí, cobran: entre **mil y tres mil euros por programa**, dependiendo
de su caché.
```

---

### Section 9: Conclusión

**Current (line 79-82):**
```
- Grabaciones intensivas de 2-3 días a la semana
- Concursantes que viajan desde toda España
- Pernoctaciones en hoteles
- Largas jornadas en el plató
```

**Issue:** "2-3 días" → should be written out

**Suggested:**
```
- Grabaciones intensivas de dos o tres días a la semana
- Concursantes que viajan desde toda España
- Pernoctaciones en hoteles
- Largas jornadas en el plató
```

**Current (line 84):**
```
El sistema de pagos es generoso —1.200€ por victoria diaria— pero está sujeto
a una fuerte presión fiscal que puede llevarse casi la mitad del bote.
```

**Issue:** "1.200€" → "mil doscientos euros"

**Suggested:**
```
El sistema de pagos es generoso, mil doscientos euros por victoria diaria, pero
está sujeto a una fuerte presión fiscal que puede llevarse casi la mitad del bote.
```

---

## Summary of Recommended Changes

### High Priority (Most Impact on TTS Quality)

1. **Write out ALL numbers**
   - 1.200 → mil doscientos
   - 19% → diecinueve por ciento
   - 2-3 → dos o tres
   - Large numbers: simplify or write out

2. **Remove all ellipsis (...)**
   - Replace with commas, colons, or just remove
   - TTS handles these badly

3. **Break very long compound sentences**
   - One idea per sentence when possible
   - Use periods instead of commas for major breaks

### Medium Priority

4. **Simplify number sequences**
   - "1.816.000 euros" → "un millón ochocientos dieciséis mil euros"
   - Or even simpler: "casi dos millones de euros"

5. **Review dash usage (—)**
   - Consider replacing em-dash (—) with commas or periods

---

## Next Steps

### Option 1: Full Optimization (Recommended)
Create an optimized version of the script:
```bash
cp public/pasapalabra/script.md public/pasapalabra/script-original.md
# Then I'll create script-optimized.md with all improvements
```

### Option 2: Test Specific Sections
Pick 2-3 problematic sections, optimize them, and test:
```bash
# Generate only sections 4 and 6 (lots of numbers)
# We can modify the script to generate specific sections
```

### Option 3: Gradual Approach
Apply changes category by category:
1. First: Numbers only
2. Test and compare
3. Then: Ellipsis removal
4. Test and compare
5. Finally: Sentence structure

**Which approach would you prefer?**
