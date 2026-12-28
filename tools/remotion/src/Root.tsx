import { Composition } from "remotion";
import { ThreadTitle } from "./ThreadTitle";

export const Root = () => (
  <Composition id="ThreadTitle" component={ThreadTitle} durationInFrames={100} fps={25} width={1920} height={1080}
    defaultProps={{ title: "20 YEARS OF MedSUT", sub: "สำนักวิชาแพทยศาสตร์ มหาวิทยาลัยเทคโนโลยีสุรนารี" }} />
);
