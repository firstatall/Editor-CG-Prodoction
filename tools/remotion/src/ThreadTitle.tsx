import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";

// Test composition: the Green Thread draws a line, then the title rises in.
export const ThreadTitle: React.FC<{ title: string; sub: string }> = ({ title, sub }) => {
  const f = useCurrentFrame();
  const ease = Easing.bezier(0.22, 1, 0.36, 1);
  const line = interpolate(f, [0, 30], [0, 1], { extrapolateRight: "clamp", easing: ease });
  const rise = interpolate(f, [20, 45], [40, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  const op = interpolate(f, [20, 45], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const subOp = interpolate(f, [38, 60], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #0F4C45, #020B0A 70%)", alignItems: "center", justifyContent: "center", fontFamily: "Kanit, sans-serif" }}>
      <div style={{ color: "#F7F4EC", fontSize: 110, fontWeight: 700, letterSpacing: 4, transform: `translateY(${rise}px)`, opacity: op, textShadow: "0 0 40px rgba(25,227,154,.35)" }}>{title}</div>
      <div style={{ width: 900 * line, height: 4, marginTop: 24, borderRadius: 2, background: "#19E39A", boxShadow: "0 0 24px #7CF2B8, 0 0 60px #19E39A" }} />
      <div style={{ color: "#9DFFD6", fontSize: 40, marginTop: 28, opacity: subOp }}>{sub}</div>
    </AbsoluteFill>
  );
};
