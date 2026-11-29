import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
const [entry, dir] = process.argv.slice(2);
const serveUrl = await bundle({ entryPoint: entry });
const CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
for (const v of ['a','b','c']) {
  const composition = await selectComposition({ serveUrl, id: 'CW04Capa', inputProps: { v }, browserExecutable: CH, chromiumOptions:{gl:'swangle'} });
  await renderStill({ composition, serveUrl, output: `${dir}/cw004-capa-${v}.jpg`, frame: 0, imageFormat: 'jpeg', jpegQuality: 92, inputProps: { v }, browserExecutable: CH, chromiumOptions:{gl:'swangle'} });
}
console.log('ok');
