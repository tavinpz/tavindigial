import React from 'react';
import { Composition, staticFile } from 'remotion';
import { WhichOne } from './WhichOne';
import { DontSong } from './DontSong';
import { DinnerSong } from './DinnerSong';
const meta = async ({ props }: any) => {
  const dados = await fetch(staticFile(`pp/${props.id}/data.json`)).then((r) => r.json());
  return { durationInFrames: dados.quadros, props: { ...props, dados } };
};
export const Root: React.FC = () => (
  <>
    <Composition id="WhichOne" component={WhichOne as any} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ id: 'wr01' }} calculateMetadata={meta} />
    <Composition id="DontSong" component={DontSong as any} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ id: 'dn01' }} calculateMetadata={meta} />
    <Composition id="DinnerSong" component={DinnerSong as any} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ id: 'dn02' }} calculateMetadata={meta} />
  </>
);
