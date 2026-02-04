import { useMemo } from 'react';
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
} from 'remotion';

// ============================================================================
// PASAPALABRA VIDEO COMPONENTS
// ============================================================================

// Pasapalabra: Slide with synchronized voice
interface PasapalabraSlideProps {
  slideNumber: number;
  voiceDuration: number;
}

const PasapalabraSlide: React.FC<PasapalabraSlideProps> = ({ slideNumber, voiceDuration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durationInFrames = voiceDuration * fps;

  // Fade in duration: 0.5 seconds
  const fadeInDuration = 0.5 * fps;
  // Fade out duration: 0.5 seconds
  const fadeOutDuration = 0.5 * fps;

  const opacity = interpolate(
    frame,
    [0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <AbsoluteFill>
      <Img
        src={staticFile(`pasapalabra/slides/${slideNumber}.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity
        }}
      />
      <Audio
        src={staticFile(`pasapalabra/voice/${slideNumber}.mp3`)}
        volume={1}
      />
    </AbsoluteFill>
  );
};

// Pasapalabra: Background music with looping and fade out
interface PasapalabraBackgroundMusicProps {
  totalDuration: number;
  fadeOutStart: number;
}

const PasapalabraBackgroundMusic: React.FC<PasapalabraBackgroundMusicProps> = ({
  totalDuration,
  fadeOutStart,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out volume in last 3 seconds
  const volume = interpolate(
    frame,
    [fadeOutStart * fps, totalDuration * fps],
    [0.08, 0], // Background music at 8% volume, fading to 0
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <Audio
      src={staticFile('pasapalabra/background.mp3')}
      volume={volume}
      loop
    />
  );
};

// Pasapalabra: End screen with fade to black
interface PasapalabraEndScreenProps {
  duration: number;
}

const PasapalabraEndScreen: React.FC<PasapalabraEndScreenProps> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out in last 3 seconds (frames: duration-3 to duration)
  const fadeStart = (duration - 3) * fps;
  const fadeEnd = duration * fps;

  const opacity = interpolate(frame, [fadeStart, fadeEnd], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <Img
        src={staticFile('end_screen.png')}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity,
        }}
      />
      {/* Black background that becomes visible as image fades */}
      <AbsoluteFill
        style={{
          backgroundColor: 'black',
          zIndex: -1,
        }}
      />
    </AbsoluteFill>
  );
};

// Pasapalabra Video Composition
export const PasapalabraVideo: React.FC = () => {
  const { fps } = useVideoConfig();

  // Voice durations in seconds (actual durations from generated MP3s)
  const voiceDurations = useMemo(
    () => [
      26.52, // Slide 1: Los Secretos de Producción de Pasapalabra
      41.78, // Slide 2: El Ritmo de Grabación
      54.89, // Slide 3: Un Día en el Plató
      45.43, // Slide 4: El Sistema de Pagos Diarios
      47.38, // Slide 5: El Gran Premio
      73.15, // Slide 6: La Fiscalidad
      47.11, // Slide 7: ¿Dejar el Trabajo para Concursar?
      45.31, // Slide 8: Curiosidades de Producción
      63.77, // Slide 9: Conclusión
    ],
    []
  );

  // Calculate frame positions for each slide
  const slideFrameStarts = useMemo(() => {
    const starts = [0];
    for (let i = 0; i < voiceDurations.length - 1; i++) {
      starts.push(starts[i] + voiceDurations[i] * fps);
    }
    return starts;
  }, [voiceDurations, fps]);

  // Total slides duration
  const totalSlidesDuration = voiceDurations.reduce((sum, dur) => sum + dur, 0);

  // End screen: 10 seconds
  const endScreenDuration = 10;

  // Total video duration
  const totalDuration = totalSlidesDuration + endScreenDuration;

  // Fade out starts 3 seconds before video ends
  const fadeOutStart = totalDuration - 3;

  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {/* Slides with synchronized voice */}
      {voiceDurations.map((duration, index) => (
        <Sequence
          key={index}
          from={slideFrameStarts[index]}
          durationInFrames={duration * fps}
        >
          <PasapalabraSlide slideNumber={index + 1} voiceDuration={duration} />
        </Sequence>
      ))}

      {/* End screen */}
      <Sequence
        from={totalSlidesDuration * fps}
        durationInFrames={endScreenDuration * fps}
      >
        <PasapalabraEndScreen duration={endScreenDuration} />
      </Sequence>

      {/* Background music (loops and fades out) */}
      <PasapalabraBackgroundMusic
        totalDuration={totalDuration}
        fadeOutStart={fadeOutStart}
      />
    </AbsoluteFill>
  );
};

// ============================================================================
// GEN-AI VIDEO COMPONENTS
// ============================================================================

// Gen-AI: Slide with synchronized voice
interface GenAISlideProps {
  slideNumber: number;
  voiceDuration: number;
}

const GenAISlide: React.FC<GenAISlideProps> = ({ slideNumber, voiceDuration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durationInFrames = voiceDuration * fps;

  // Fade in duration: 0.5 seconds
  const fadeInDuration = 0.5 * fps;
  // Fade out duration: 0.5 seconds
  const fadeOutDuration = 0.5 * fps;

  const opacity = interpolate(
    frame,
    [0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <AbsoluteFill>
      <Img
        src={staticFile(`gen-ai/slides/${slideNumber}.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity
        }}
      />
      <Audio
        src={staticFile(`gen-ai/voice/${slideNumber}.mp3`)}
        volume={1}
      />
    </AbsoluteFill>
  );
};

// Gen-AI: Background music with looping and fade out
interface GenAIBackgroundMusicProps {
  totalDuration: number;
  fadeOutStart: number;
}

const GenAIBackgroundMusic: React.FC<GenAIBackgroundMusicProps> = ({
  totalDuration,
  fadeOutStart,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out volume in last 3 seconds
  const volume = interpolate(
    frame,
    [fadeOutStart * fps, totalDuration * fps],
    [0.08, 0], // Background music at 8% volume, fading to 0
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <Audio
      src={staticFile('gen-ai/background-genai.mp3')}
      volume={volume}
      loop
    />
  );
};

// Gen-AI: End screen with fade to black
interface GenAIEndScreenProps {
  duration: number;
}

const GenAIEndScreen: React.FC<GenAIEndScreenProps> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out in last 3 seconds (frames: duration-3 to duration)
  const fadeStart = (duration - 3) * fps;
  const fadeEnd = duration * fps;

  const opacity = interpolate(frame, [fadeStart, fadeEnd], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <Img
        src={staticFile('end_screen.png')}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity,
        }}
      />
      {/* Black background that becomes visible as image fades */}
      <AbsoluteFill
        style={{
          backgroundColor: 'black',
          zIndex: -1,
        }}
      />
    </AbsoluteFill>
  );
};

// Gen-AI Video Composition
export const GenAIVideo: React.FC = () => {
  const { fps } = useVideoConfig();

  // Voice durations in seconds (actual durations from generated MP3s)
  const voiceDurations = useMemo(
    () => [
      69.38,  // Slide 1: Inteligencia Artificial Generativa: Una Guía para No Técnicos
      62.42,  // Slide 2: ¿Qué es la IA Generativa?
      68.54,  // Slide 3: Generación de Imágenes: De la Idea al Píxel
      65.71,  // Slide 4: Generación de Video: El Siguiente Nivel de Complejidad
      72.02,  // Slide 5: Generación Musical: Cuando la IA Compone
      72.43,  // Slide 6: El Factor Creatividad: Herramienta vs. Artista
      62.04,  // Slide 7: Limitaciones Actuales: Lo Que Aún No Funciona Bien
      64.30,  // Slide 8: El Futuro: ¿Hacia Dónde Vamos?
      60.22,  // Slide 9: Conclusión: Herramientas Poderosas en Manos Humanas
    ],
    []
  );

  // Calculate frame positions for each slide
  const slideFrameStarts = useMemo(() => {
    const starts = [0];
    for (let i = 0; i < voiceDurations.length - 1; i++) {
      starts.push(starts[i] + voiceDurations[i] * fps);
    }
    return starts;
  }, [voiceDurations, fps]);

  // Total slides duration
  const totalSlidesDuration = voiceDurations.reduce((sum, dur) => sum + dur, 0);

  // End screen: 10 seconds
  const endScreenDuration = 10;

  // Total video duration
  const totalDuration = totalSlidesDuration + endScreenDuration;

  // Fade out starts 3 seconds before video ends
  const fadeOutStart = totalDuration - 3;

  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {/* Slides with synchronized voice */}
      {voiceDurations.map((duration, index) => (
        <Sequence
          key={index}
          from={slideFrameStarts[index]}
          durationInFrames={duration * fps}
        >
          <GenAISlide slideNumber={index + 1} voiceDuration={duration} />
        </Sequence>
      ))}

      {/* End screen */}
      <Sequence
        from={totalSlidesDuration * fps}
        durationInFrames={endScreenDuration * fps}
      >
        <GenAIEndScreen duration={endScreenDuration} />
      </Sequence>

      {/* Background music (loops and fades out) */}
      <GenAIBackgroundMusic
        totalDuration={totalDuration}
        fadeOutStart={fadeOutStart}
      />
    </AbsoluteFill>
  );
};

// ============================================================================
// AI-DIVIDE VIDEO COMPONENTS
// ============================================================================

// AI-Divide: Slide with synchronized voice
interface AIDivideSlideProps {
  slideNumber: number;
  voiceDuration: number;
}

const AIDivideSlide: React.FC<AIDivideSlideProps> = ({ slideNumber, voiceDuration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durationInFrames = voiceDuration * fps;

  // Fade in duration: 0.5 seconds
  const fadeInDuration = 0.5 * fps;
  // Fade out duration: 0.5 seconds
  const fadeOutDuration = 0.5 * fps;

  const opacity = interpolate(
    frame,
    [0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  // Watermark position rotates through corners
  const cornerIndex = (slideNumber - 1) % 4;
  const watermarkPosition = {
    0: { top: -2, left: 20 },      // top-left
    1: { top: -2, right: 20 },     // top-right
    2: { bottom: 1, left: 20 },   // bottom-left
    3: { bottom: 1, right: 20 },  // bottom-right
  }[cornerIndex];

  return (
    <AbsoluteFill>
      <Img
        src={staticFile(`ai-divide/slides/${slideNumber}.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity
        }}
      />
      <div
        style={{
          position: 'absolute',
          ...watermarkPosition,
          fontSize: 16,
          fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
          fontWeight: 300,
          color: 'black',
          opacity: opacity * 0.9,
          zIndex: 10,
        }}
      >
        @luisnomad
      </div>
      <Audio
        src={staticFile(`ai-divide/voice/${slideNumber}.mp3`)}
        volume={1}
      />
    </AbsoluteFill>
  );
};

// AI-Divide: Background music with looping and fade out
interface AIDivideBackgroundMusicProps {
  totalDuration: number;
  fadeOutStart: number;
}

const AIDivideBackgroundMusic: React.FC<AIDivideBackgroundMusicProps> = ({
  totalDuration,
  fadeOutStart,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out volume in last 3 seconds
  const volume = interpolate(
    frame,
    [fadeOutStart * fps, totalDuration * fps],
    [0.08, 0], // Background music at 8% volume, fading to 0
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <Audio
      src={staticFile('ai-divide/background-ai-divide.mp3')}
      volume={volume}
      loop
    />
  );
};

// AI-Divide: End screen with fade to black
interface AIDivideEndScreenProps {
  duration: number;
}

const AIDivideEndScreen: React.FC<AIDivideEndScreenProps> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out in last 3 seconds (frames: duration-3 to duration)
  const fadeStart = (duration - 3) * fps;
  const fadeEnd = duration * fps;

  const opacity = interpolate(frame, [fadeStart, fadeEnd], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <Img
        src={staticFile('end_screen.png')}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity,
        }}
      />
      {/* Black background that becomes visible as image fades */}
      <AbsoluteFill
        style={{
          backgroundColor: 'black',
          zIndex: -1,
        }}
      />
    </AbsoluteFill>
  );
};

// AI-Divide Video Composition
export const AIDivideVideo: React.FC = () => {
  const { fps } = useVideoConfig();

  // Voice durations in seconds (actual durations from generated MP3s)
  const voiceDurations = useMemo(
    () => [
      81.65,  // Slide 1: Intro
      53.50,  // Slide 2: El Abismo que se Abre Ante Nosotros
      86.35,  // Slide 3: Las Dos Realidades Paralelas
      64.15,  // Slide 4: El Costo Invisible de la Negación
      61.80,  // Slide 5: El Efecto Multiplicador del Compromiso del Líder
      63.12,  // Slide 6: La Transformación del Panorama Laboral
      74.33,  // Slide 7: Supervivencia Empresarial: La Ventana se Está Cerrando
      84.14,  // Slide 8: El Imperativo de la Transformación
    ],
    []
  );

  // Calculate frame positions for each slide
  const slideFrameStarts = useMemo(() => {
    const starts = [0];
    for (let i = 0; i < voiceDurations.length - 1; i++) {
      starts.push(starts[i] + voiceDurations[i] * fps);
    }
    return starts;
  }, [voiceDurations, fps]);

  // Total slides duration
  const totalSlidesDuration = voiceDurations.reduce((sum, dur) => sum + dur, 0);

  // End screen: 10 seconds
  const endScreenDuration = 10;

  // Total video duration
  const totalDuration = totalSlidesDuration + endScreenDuration;

  // Fade out starts 3 seconds before video ends
  const fadeOutStart = totalDuration - 3;

  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {/* Slides with synchronized voice */}
      {voiceDurations.map((duration, index) => (
        <Sequence
          key={index}
          from={slideFrameStarts[index]}
          durationInFrames={duration * fps}
        >
          <AIDivideSlide slideNumber={index + 1} voiceDuration={duration} />
        </Sequence>
      ))}

      {/* End screen */}
      <Sequence
        from={totalSlidesDuration * fps}
        durationInFrames={endScreenDuration * fps}
      >
        <AIDivideEndScreen duration={endScreenDuration} />
      </Sequence>

      {/* Background music (loops and fades out) */}
      <AIDivideBackgroundMusic
        totalDuration={totalDuration}
        fadeOutStart={fadeOutStart}
      />
    </AbsoluteFill>
  );
};

// ============================================================================
// IA-INTELIGENCIA VIDEO COMPONENTS
// ============================================================================

// IA-Inteligencia: Slide with synchronized voice
interface IAInteligenciaSlideProps {
  slideNumber: number;
  voiceDuration: number;
}

const IAInteligenciaSlide: React.FC<IAInteligenciaSlideProps> = ({ slideNumber, voiceDuration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durationInFrames = voiceDuration * fps;

  // Fade in duration: 0.5 seconds
  const fadeInDuration = 0.5 * fps;
  // Fade out duration: 0.5 seconds
  const fadeOutDuration = 0.5 * fps;

  const opacity = interpolate(
    frame,
    [0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  // Watermark position rotates through corners
  const cornerIndex = (slideNumber - 1) % 4;
  const watermarkPosition = {
    0: { top: -2, left: 20 },      // top-left
    1: { top: -2, right: 20 },     // top-right
    2: { bottom: 1, left: 20 },    // bottom-left
    3: { bottom: 1, right: 20 },   // bottom-right
  }[cornerIndex];

  return (
    <AbsoluteFill>
      <Img
        src={staticFile(`ia-inteligencia/slides/${slideNumber}.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity
        }}
      />
      <div
        style={{
          position: 'absolute',
          ...watermarkPosition,
          fontSize: 16,
          fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
          fontWeight: 300,
          color: 'white',
          textShadow: '1px 1px 2px rgba(0,0,0,0.8), -1px -1px 2px rgba(0,0,0,0.8), 1px -1px 2px rgba(0,0,0,0.8), -1px 1px 2px rgba(0,0,0,0.8)',
          opacity: opacity * 0.9,
          zIndex: 10,
        }}
      >
        @luisnomad
      </div>
      <Audio
        src={staticFile(`ia-inteligencia/voice/${slideNumber}.mp3`)}
        volume={1}
      />
    </AbsoluteFill>
  );
};

// IA-Inteligencia: Background music with looping and fade out
interface IAInteligenciaBackgroundMusicProps {
  totalDuration: number;
  fadeOutStart: number;
}

const IAInteligenciaBackgroundMusic: React.FC<IAInteligenciaBackgroundMusicProps> = ({
  totalDuration,
  fadeOutStart,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out volume in last 3 seconds
  const volume = interpolate(
    frame,
    [fadeOutStart * fps, totalDuration * fps],
    [0.08, 0], // Background music at 8% volume, fading to 0
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <Audio
      src={staticFile('ia-inteligencia/background-ai-intelligent.mp3')}
      volume={volume}
      loop
    />
  );
};

// IA-Inteligencia: End screen with fade to black
interface IAInteligenciaEndScreenProps {
  duration: number;
}

const IAInteligenciaEndScreen: React.FC<IAInteligenciaEndScreenProps> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out in last 3 seconds (frames: duration-3 to duration)
  const fadeStart = (duration - 3) * fps;
  const fadeEnd = duration * fps;

  const opacity = interpolate(frame, [fadeStart, fadeEnd], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <Img
        src={staticFile('end_screen.png')}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity,
        }}
      />
      {/* Black background that becomes visible as image fades */}
      <AbsoluteFill
        style={{
          backgroundColor: 'black',
          zIndex: -1,
        }}
      />
    </AbsoluteFill>
  );
};

// IA-Inteligencia Video Composition
export const IAInteligenciaVideo: React.FC = () => {
  const { fps } = useVideoConfig();

  // Voice durations in seconds (actual durations from generated MP3s)
  const voiceDurations = useMemo(
    () => [
      40.97,  // Slide 1: ¿Es la Inteligencia Artificial Realmente "Inteligente"?
      45.46,  // Slide 2: La Gran Ilusión: Cuando Hablar Bien No Es Pensar
      37.85,  // Slide 3: Tokens: Los Ladrillos Invisibles del Lenguaje
      39.60,  // Slide 4: La Memoria Que No Existe: Viviendo en el Presente Eterno
      32.11,  // Slide 5: El Contexto: La Ventana Mágica de la Coherencia
      36.86,  // Slide 6: Las Alucinaciones: Cuando la Predicción Falla Espectacularmente
      36.53,  // Slide 7: No Es Imagen, No Es Video: Todo Son Tokens
      38.98,  // Slide 8: El Truco del Pensamiento: Pensar en Voz Alta Para Acertar Mejor
      37.99,  // Slide 9: Inteligencia vs. Predicción: Redefiniendo las Palabras
      53.64,  // Slide 10: El Futuro: Herramientas Brillantes Sin Conciencia
    ],
    []
  );

  // Calculate frame positions for each slide
  const slideFrameStarts = useMemo(() => {
    const starts = [0];
    for (let i = 0; i < voiceDurations.length - 1; i++) {
      starts.push(starts[i] + voiceDurations[i] * fps);
    }
    return starts;
  }, [voiceDurations, fps]);

  // Total slides duration
  const totalSlidesDuration = voiceDurations.reduce((sum, dur) => sum + dur, 0);

  // End screen: 10 seconds
  const endScreenDuration = 10;

  // Total video duration
  const totalDuration = totalSlidesDuration + endScreenDuration;

  // Fade out starts 3 seconds before video ends
  const fadeOutStart = totalDuration - 3;

  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {/* Slides with synchronized voice */}
      {voiceDurations.map((duration, index) => (
        <Sequence
          key={index}
          from={slideFrameStarts[index]}
          durationInFrames={duration * fps}
        >
          <IAInteligenciaSlide slideNumber={index + 1} voiceDuration={duration} />
        </Sequence>
      ))}

      {/* End screen */}
      <Sequence
        from={totalSlidesDuration * fps}
        durationInFrames={endScreenDuration * fps}
      >
        <IAInteligenciaEndScreen duration={endScreenDuration} />
      </Sequence>

      {/* Background music (loops and fades out) */}
      <IAInteligenciaBackgroundMusic
        totalDuration={totalDuration}
        fadeOutStart={fadeOutStart}
      />
    </AbsoluteFill>
  );
};

// ============================================================================
// DESINFORMACION VIDEO COMPONENTS
// ============================================================================

// Desinformacion: Slide with synchronized voice
interface DesinformacionSlideProps {
  slideNumber: number;
  voiceDuration: number;
}

const DesinformacionSlide: React.FC<DesinformacionSlideProps> = ({ slideNumber, voiceDuration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durationInFrames = voiceDuration * fps;

  // Fade in duration: 0.5 seconds
  const fadeInDuration = 0.5 * fps;
  // Fade out duration: 0.5 seconds
  const fadeOutDuration = 0.5 * fps;

  const opacity = interpolate(
    frame,
    [0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  // Watermark position rotates through corners
  const cornerIndex = (slideNumber - 1) % 4;
  const watermarkPosition = {
    0: { top: -2, left: 20 },      // top-left
    1: { top: -2, right: 20 },     // top-right
    2: { bottom: 1, left: 20 },    // bottom-left
    3: { bottom: 1, right: 20 },   // bottom-right
  }[cornerIndex];

  return (
    <AbsoluteFill>
      <Img
        src={staticFile(`desinformacion/slides/${slideNumber}.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity
        }}
      />
      <div
        style={{
          position: 'absolute',
          ...watermarkPosition,
          fontSize: 16,
          fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
          fontWeight: 300,
          color: 'white',
          textShadow: '1px 1px 2px rgba(0,0,0,0.8), -1px -1px 2px rgba(0,0,0,0.8), 1px -1px 2px rgba(0,0,0,0.8), -1px 1px 2px rgba(0,0,0,0.8)',
          opacity: opacity * 0.9,
          zIndex: 10,
        }}
      >
        @luisnomad
      </div>
      <Audio
        src={staticFile(`desinformacion/voice/${slideNumber}.mp3`)}
        volume={1}
      />
    </AbsoluteFill>
  );
};

// Desinformacion: Background music with looping and fade out
interface DesinformacionBackgroundMusicProps {
  totalDuration: number;
  fadeOutStart: number;
}

const DesinformacionBackgroundMusic: React.FC<DesinformacionBackgroundMusicProps> = ({
  totalDuration,
  fadeOutStart,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out volume in last 3 seconds
  const volume = interpolate(
    frame,
    [fadeOutStart * fps, totalDuration * fps],
    [0.08, 0], // Background music at 8% volume, fading to 0
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <Audio
      src={staticFile('desinformacion/background-desinformacion.mp3')}
      volume={volume}
      loop
    />
  );
};

// Desinformacion: End screen with fade to black
interface DesinformacionEndScreenProps {
  duration: number;
}

const DesinformacionEndScreen: React.FC<DesinformacionEndScreenProps> = ({ duration }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Fade out in last 3 seconds (frames: duration-3 to duration)
  const fadeStart = (duration - 3) * fps;
  const fadeEnd = duration * fps;

  const opacity = interpolate(frame, [fadeStart, fadeEnd], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <Img
        src={staticFile('end_screen.png')}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          opacity,
        }}
      />
      {/* Black background that becomes visible as image fades */}
      <AbsoluteFill
        style={{
          backgroundColor: 'black',
          zIndex: -1,
        }}
      />
    </AbsoluteFill>
  );
};

// Desinformacion Video Composition
export const DesinformacionVideo: React.FC = () => {
  const { fps } = useVideoConfig();

  // Voice durations in seconds (actual durations from generated MP3s)
  const voiceDurations = useMemo(
    () => [
      52.06,  // Slide 1
      67.01,  // Slide 2
      67.90,  // Slide 3
      72.94,  // Slide 4
      75.10,  // Slide 5
      79.54,  // Slide 6
      88.61,  // Slide 7
      52.01,  // Slide 8
    ],
    []
  );

  // Calculate frame positions for each slide
  const slideFrameStarts = useMemo(() => {
    const starts = [0];
    for (let i = 0; i < voiceDurations.length - 1; i++) {
      starts.push(starts[i] + voiceDurations[i] * fps);
    }
    return starts;
  }, [voiceDurations, fps]);

  // Total slides duration
  const totalSlidesDuration = voiceDurations.reduce((sum, dur) => sum + dur, 0);

  // End screen: 10 seconds
  const endScreenDuration = 10;

  // Total video duration
  const totalDuration = totalSlidesDuration + endScreenDuration;

  // Fade out starts 3 seconds before video ends
  const fadeOutStart = totalDuration - 3;

  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {/* Slides with synchronized voice */}
      {voiceDurations.map((duration, index) => (
        <Sequence
          key={index}
          from={slideFrameStarts[index]}
          durationInFrames={duration * fps}
        >
          <DesinformacionSlide slideNumber={index + 1} voiceDuration={duration} />
        </Sequence>
      ))}

      {/* End screen */}
      <Sequence
        from={totalSlidesDuration * fps}
        durationInFrames={endScreenDuration * fps}
      >
        <DesinformacionEndScreen duration={endScreenDuration} />
      </Sequence>

      {/* Background music (loops and fades out) */}
      <DesinformacionBackgroundMusic
        totalDuration={totalDuration}
        fadeOutStart={fadeOutStart}
      />
    </AbsoluteFill>
  );
};
