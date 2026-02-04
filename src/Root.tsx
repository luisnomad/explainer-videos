import "./index.css";
import { Composition } from "remotion";
import { PasapalabraVideo, GenAIVideo, AIDivideVideo, IAInteligenciaVideo, DesinformacionVideo } from "./Composition";

export const RemotionRoot: React.FC = () => {
  // Pasapalabra: 445.34 seconds (slides) + 10 seconds (end screen) = 455.34 seconds
  // At 30 fps = 13,660 frames
  const pasapalabraDurationInFrames = 13660;

  // Gen-AI: 597.07 seconds (slides) + 10 seconds (end screen) = 607.07 seconds
  // At 30 fps = 18,212 frames
  const genAIDurationInFrames = 18212;

  // AI-Divide: 569.04 seconds (slides) + 10 seconds (end screen) = 579.04 seconds
  // At 30 fps = 17,371 frames
  const aiDivideDurationInFrames = 17371;

  // IA-Inteligencia: 399.98 seconds (slides) + 10 seconds (end screen) = 409.98 seconds
  // At 30 fps = 12,299 frames
  const iaInteligenciaDurationInFrames = 12299;

  // Desinformacion: 555.14 seconds (slides) + 10 seconds (end screen) = 565.14 seconds
  // At 30 fps = 16,954 frames
  const desinformacionDurationInFrames = 16954;

  return (
    <>
      <Composition
        id="Pasapalabra"
        component={PasapalabraVideo}
        durationInFrames={pasapalabraDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="GenAI"
        component={GenAIVideo}
        durationInFrames={genAIDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="AIDivide"
        component={AIDivideVideo}
        durationInFrames={aiDivideDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="IAInteligencia"
        component={IAInteligenciaVideo}
        durationInFrames={iaInteligenciaDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="Desinformacion"
        component={DesinformacionVideo}
        durationInFrames={desinformacionDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
