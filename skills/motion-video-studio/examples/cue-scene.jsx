// Copy to a Remotion project beside cues.json. Put the locked mix in public/mix.wav.
import React from 'react';
import {AbsoluteFill, Audio, Composition, registerRoot, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {Euler, Vector3} from 'three';
import cues from './cues.json';

const layouts = [['Story', 1080, 1920], ['Feed', 1080, 1350], ['Wide', 1920, 1080]];
const seconds = 8;
const title = 'Orbit';

function Scene() {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const wide = width > height;
  const t = frame / fps;
  const beat = cues.beats.findLast(f => f <= frame);
  const pulse = beat === undefined ? 0 : Math.exp(-9 * (frame - beat) / fps);
  const active = cues.words.filter(w => w.start <= frame && frame < w.end);
  const x = width * (wide ? 0.68 : 0.5);
  const y = height * (wide ? 0.46 : 0.45);
  const radius = Math.min(width, height) * 0.245;
  const dots = Array.from({length: 96}, (_, i) => {
    const a = i * Math.PI / 16 + t * 0.7;
    const point = new Vector3(Math.cos(a), Math.sin(a), 0)
      .applyEuler(new Euler(1.12, 0.25, Math.floor(i / 32) * Math.PI / 3 + t * 0.2, 'ZXY'));
    const scale = 4 / (4 - point.z);
    return {i, z: point.z, node: <circle key={i} cx={x + radius * point.x * scale}
      cy={y + radius * point.y * scale} r={(i % 8 ? 5 : 12 + 6 * pulse) * scale}
      fill={i % 8 ? '#e0ebe9' : '#ff9760'} opacity={0.72 + point.z * 0.26}/>};
  }).sort((a, b) => a.z - b.z);
  return <AbsoluteFill style={{backgroundColor: '#101c28', color: 'white', fontFamily: 'Arial'}}>
    <Audio src={staticFile('mix.wav')}/>
    <svg width={width} height={height}>
      {dots.filter(p => p.z < 0).map(p => p.node)}
      <circle cx={x} cy={y} r={radius * (0.35 + 0.04 * pulse)} fill="#9ae6ce"/>
      {dots.filter(p => p.z >= 0).map(p => p.node)}
      <text x={width * (wide ? 0.12 : 0.5)} y={height * (wide ? 0.5 : 0.2)}
        textAnchor={wide ? 'start' : 'middle'} fill="#f5f0df" fontSize={112} fontWeight="bold">{title}</text>
    </svg>
    <div style={{position: 'absolute', top: '72%', left: '12%', width: '76%', textAlign: 'center', fontSize: 58}}>
      {active.map(w => w.text).join(' ')}
    </div>
  </AbsoluteFill>;
}

function Root() {
  return layouts.map(([id, width, height]) => <Composition key={id} id={id} component={Scene}
    width={width} height={height} fps={cues.fps} durationInFrames={Math.round(seconds * cues.fps)}/>);
}

registerRoot(Root);
