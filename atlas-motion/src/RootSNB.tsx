import React from 'react';
import { Composition, staticFile } from 'remotion';
import { SNBVideo } from './snb/Video';
// Entrada enxuta só com o Strong Not Big (render e quadros sem puxar as cenas dos outros canais).
export const RootSNB: React.FC = () => (
  <Composition id="SNBVideo" component={SNBVideo as any} width={1920} height={1080} fps={30} durationInFrames={300} defaultProps={{ pasta: 'snb/v07' }}
    calculateMetadata={async ({ props }: any) => { const tempos = await fetch(staticFile(`${props.pasta}/tempos.json`)).then((x) => x.json()); return { durationInFrames: props.n || Math.ceil(tempos.total * 30), props: { ...props, tempos } }; }} />
);
