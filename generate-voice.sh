#!/bin/bash

# Voice generation script for Pasapalabra video
# Uses macOS built-in TTS to generate Spanish voice files

PROJECT_DIR="public/pasapalabra"
VOICE_DIR="$PROJECT_DIR/voice"
SCRIPT_FILE="$PROJECT_DIR/script.md"

# Male Spanish voice (Spain) - Reed is a professional-sounding male voice
# Other male options: "Eddy", "Grandpa", "Rocko"
VOICE="Reed"
LANG="es_ES"

# Create voice directory if it doesn't exist
mkdir -p "$VOICE_DIR"

# Extract sections from script.md and generate voice files
echo "Generating voice files from script.md..."

# Section 1: Los Secretos de Producción de Pasapalabra
say -v "$VOICE" -o "$VOICE_DIR/1.aiff" "¿Alguna vez te has preguntado qué hay detrás de uno de los concursos más exitosos de la televisión española? En este vídeo vamos a desvelar los secretos que nunca te han contado sobre Pasapalabra. Descubre cómo es realmente la vida de un concursante, cuántas veces van a grabar al plató, cuánto dinero ganan de verdad, y lo más importante... cuánto se queda Hacienda si ganan el bote. ¡No te vayas! Esto te va a sorprender."
ffmpeg -i "$VOICE_DIR/1.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/1.mp3" -y 2>/dev/null
rm "$VOICE_DIR/1.aiff"
echo "Generated 1.mp3"

# Section 2: El Ritmo de Grabación
say -v "$VOICE" -o "$VOICE_DIR/2.aiff" "Aquí viene la primera revelación: en Pasapalabra se graban aproximadamente 3 programas diarios durante 2 días a la semana... aunque a veces son 3 días. Sí, has oído bien. Esa intensiva jornada de grabación permite tener contenido para toda la semana. Pero esto tiene sus consecuencias. Los concursantes deben viajar a Madrid desde sus ciudades de origen, pernoctar en hoteles, y pasar largas jornadas en los estudios de Atresmedia en San Sebastián de los Reyes. El proceso es tan exigente que algunos concursantes, como Orestes, de Burgos, y Rafa, de Sevilla, deben organizar sus vidas completamente alrededor de estos días de grabación."
ffmpeg -i "$VOICE_DIR/2.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/2.mp3" -y 2>/dev/null
rm "$VOICE_DIR/2.aiff"
echo "Generated 2.mp3"

# Section 3: Un Día en el Plató
say -v "$VOICE" -o "$VOICE_DIR/3.aiff" "Prepárate, porque el día de grabación comienza... ¡el día anterior! Los concursantes viajan a Madrid y pasan la noche en un hotel. Por la mañana, tras el desayuno, se dirigen a los estudios. Allí se encuentran en la cafetería, se ponen al día, e incluso... comparten palabras complicadas que pueden salir en El Rosco. Sí, hay cierta camaradería entre rivales. Después del maquillaje, comienza la grabación de las pruebas que otorgan segundos para el rosco. Tras una breve pausa de 10 minutos, llega el momento más importante: la grabación de El Rosco. Y aquí viene un dato curioso: los roscos se graban dos veces. ¿Por qué? Para que el equipo verifique que todas las respuestas son correctas antes de dar el 'sí' definitivo. Esto explica ese pequeño corte casi imperceptible que se vio cuando Pablo Díaz ganó el bote."
ffmpeg -i "$VOICE_DIR/3.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/3.mp3" -y 2>/dev/null
rm "$VOICE_DIR/3.aiff"
echo "Generated 3.mp3"

# Section 4: El Sistema de Pagos Diarios
say -v "$VOICE" -o "$VOICE_DIR/4.aiff" "Ahora vamos con el dinero. Los concursantes acumulan euros por cada programa en el que se proclaman ganadores del día. La cantidad es de 1.200 euros por victoria... una cifra superior al salario mínimo interprofesional de España, que en 2025 es de 1.184€. Si ambos concursantes quedan empatados, cada uno recibe 600 euros. Este dinero se va acumulando día a día y se suma a cualquier premio posterior. Pero ojo, hay una regla importante: si un concursante gana el bote millonario, pierde todo el dinero acumulado por victorias diarias. Solo el concursante que abandona sin ganar el bote se lleva su acumulado. Cruel, pero son las reglas del juego."
ffmpeg -i "$VOICE_DIR/4.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/4.mp3" -y 2>/dev/null
rm "$VOICE_DIR/4.aiff"
echo "Generated 4.mp3"

# Section 5: El Gran Premio
say -v "$VOICE" -o "$VOICE_DIR/5.aiff" "Cuando un concursante logra completar El Rosco y ganar el bote acumulado, el premio se valida en el programa para asegurar que no haya errores. El dinero se entrega mediante transferencia bancaria a una cuenta proporcionada por el concursante. Pero atención... el ganador no recibe la cantidad íntegra. Hacienda retiene inicialmente el 19% del premio. Por ejemplo, de un bote de 1.816.000 euros, el que ganó Óscar Díaz, la Agencia Tributaria se queda con aproximadamente 345.040 euros de entrada, y el concursante recibe unos 1.470.960 euros en su cuenta. El proceso puede tardar algunos días o semanas, dependiendo de los trámites administrativos de la productora y la cadena."
ffmpeg -i "$VOICE_DIR/5.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/5.mp3" -y 2>/dev/null
rm "$VOICE_DIR/5.aiff"
echo "Generated 5.mp3"

# Section 6: La Fiscalidad
say -v "$VOICE" -o "$VOICE_DIR/6.aiff" "Y ahora viene la parte que duele. El premio del bote está sujeto a una fuerte carga fiscal. Además de la retención inicial del 19%, el concursante debe declarar el premio en su Declaración de la Renta del año siguiente, ya que se considera una ganancia patrimonial. Aquí es donde la cosa se pone interesante: el porcentaje total que se lleva Hacienda varía según la comunidad autónoma de residencia. Normalmente oscila entre el 43% y el 47% del premio total. Sí, casi la mitad. Veamos ejemplos reales: Óscar Díaz, de Madrid, pagó aproximadamente el 43,5% de sus 1.816.000 euros, quedándose con unos 1.026.040 euros netos."
ffmpeg -i "$VOICE_DIR/6.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/6.mp3" -y 2>/dev/null
rm "$VOICE_DIR/6.aiff"
echo "Generated 6.mp3"

# Section 7: Pablo Díaz example
say -v "$VOICE" -o "$VOICE_DIR/7.aiff" "Pablo Díaz, de Tenerife, pero residente en Madrid, tuvo que pagar aproximadamente el 45%, llevándose alrededor de 1.000.000 de euros de sus 1.828.000 euros. Él mismo lo confirmó en El Hormiguero: 'Aquí en Madrid se queda como un millón limpio.' La diferencia entre comunidades puede significar más de 100.000 euros. Eso sí que es una diferencia importante."
ffmpeg -i "$VOICE_DIR/7.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/7.mp3" -y 2>/dev/null
rm "$VOICE_DIR/7.aiff"
echo "Generated 7.mp3"

# Section 8: ¿Dejar el Trabajo?
say -v "$VOICE" -o "$VOICE_DIR/8.aiff" "Aquí viene otra sorpresa: contrariamente a lo que muchos piensan, los concursantes de Pasapalabra NO tienen que dejar sus trabajos para participar. Como solo graban 2-3 días a la semana, la mayoría compatibiliza su vida laboral con el concurso. Algunos ejemplos: Rosa, una de las concursantes más populares, es profesora y tiene su trabajo actualmente aparcado, con la intención de volver cuando termine su etapa en el programa. Otros concursantes han mantenido sus empleos durante meses, o incluso años, de participación. El sacrificio es considerable, prepararse consume mucho tiempo, pero no requiere abandonar la vida profesional. Algunos lo describen como 'casi como una oposición'. Imaginaos las horas de estudio."
ffmpeg -i "$VOICE_DIR/8.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/8.mp3" -y 2>/dev/null
rm "$VOICE_DIR/8.aiff"
echo "Generated 8.mp3"

# Section 9: Curiosidades y Conclusión
say -v "$VOICE" -o "$VOICE_DIR/9.aiff" "Vamos con algunos datos fascinantes sobre cómo se produce Pasapalabra: Los Roscos, como ya hemos mencionado, se graban dos veces. Primera vez: el concursante responde. Producción comprueba que todas las respuestas sean correctas, incluyendo sinónimos válidos. Segunda vez: se graba con el 'sí' definitivo del presentador. En el montaje final se unen las respuestas de la primera grabación con las afirmaciones de la segunda. Los Invitados: Cada tres programas cambian los invitados famosos... 8 por semana. Y sí, cobran: entre 1.000 y 3.000 euros por programa, dependiendo de su caché. No está nada mal para pasar unas horas en el plató, ¿verdad? Pasapalabra es mucho más que lo que vemos en pantalla. Detrás existe una compleja maquinaria de producción. El sistema de pagos es generoso, 1.200€ por victoria diaria, pero está sujeto a una fuerte presión fiscal que puede llevarse casi la mitad del bote. Lo más importante: no es necesario dejar el trabajo para participar, lo que permite a concursantes de diversos perfiles profesionales competir por el sueño de llevarse el millonario premio... sin renunciar a su vida laboral. Y ahora dime, ¿te animarías a presentarte a Pasapalabra? ¡Déjamelo en los comentarios! Y si te ha gustado el vídeo, ya sabes: like, suscríbete y activa la campanita para no perderte más secretos de la televisión. ¡Nos vemos en el próximo vídeo!"
ffmpeg -i "$VOICE_DIR/9.aiff" -acodec libmp3lame -b:a 192k "$VOICE_DIR/9.mp3" -y 2>/dev/null
rm "$VOICE_DIR/9.aiff"
echo "Generated 9.mp3"

echo ""
echo "✅ Voice generation complete! 9 MP3 files created in $VOICE_DIR"
